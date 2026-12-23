#!/usr/bin/env python3
"""Build a lean, portable HONESTLY Skill package and ChatGPT Project context."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SKILL_DIR = ROOT / ".agents" / "skills" / "honestly"
DEFAULT_OUTPUT_DIR = ROOT / "dist"
DEFAULT_LICENSE_FILE = ROOT / "LICENSE"
DEFAULT_NOTICE_FILE = ROOT / "NOTICE"

RESOURCE_DIRS = ("references", "examples")
ALLOWED_FRONTMATTER_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
FIELD_PATTERN = re.compile(r"^([a-z][a-z-]*):(?:\s*(.*))?$")
METADATA_PATTERN = re.compile(r"^  ([A-Za-z0-9_-]+):\s*(.*?)\s*$")
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MARKDOWN_LINK_PATTERN = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
XML_TAG_PATTERN = re.compile(r"</?[A-Za-z][^>]*>")


class SkillPackageError(Exception):
    """Raised when a skill cannot be validated or packaged safely."""


def _scalar(value: str) -> str:
    """Read the simple scalar values used by this project's frontmatter."""
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def _parse_frontmatter(frontmatter: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    current_key: str | None = None
    metadata_keys: set[str] = set()

    for line_number, line in enumerate(frontmatter.splitlines(), start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue

        if line[0].isspace():
            if current_key != "metadata":
                raise SkillPackageError(
                    f"Unexpected indented YAML in frontmatter at line {line_number}."
                )
            metadata_match = METADATA_PATTERN.match(line)
            if not metadata_match:
                raise SkillPackageError(
                    f"Metadata must be a flat string mapping at line {line_number}."
                )
            metadata_key, metadata_value = metadata_match.groups()
            if metadata_key in metadata_keys:
                raise SkillPackageError(
                    f"Duplicate metadata key: {metadata_key}"
                )
            if not metadata_value:
                raise SkillPackageError(
                    f"Metadata values must be non-empty strings at line {line_number}."
                )
            metadata_keys.add(metadata_key)
            continue

        match = FIELD_PATTERN.match(line)
        if not match:
            raise SkillPackageError(
                f"Unsupported YAML frontmatter syntax at line {line_number}."
            )

        key, value = match.groups()
        if key not in ALLOWED_FRONTMATTER_FIELDS:
            raise SkillPackageError(f"Unsupported frontmatter field: {key}")
        if key in fields:
            raise SkillPackageError(f"Duplicate frontmatter field: {key}")
        if key == "metadata" and value:
            raise SkillPackageError(
                "Metadata must use a flat YAML mapping with one key per line."
            )

        fields[key] = _scalar(value or "")
        current_key = key

    return fields


def _validate_markdown_links(markdown: str, source_file: Path, skill_dir: Path) -> None:
    """Validate local Markdown links without allowing paths outside the Skill."""
    missing: list[str] = []

    for match in MARKDOWN_LINK_PATTERN.finditer(markdown):
        raw_target = match.group(1).strip()
        if raw_target.startswith("<") and ">" in raw_target:
            target_text = raw_target[1:raw_target.index(">")]
        else:
            target_text = raw_target.split(maxsplit=1)[0] if raw_target else ""

        parsed = urlsplit(target_text)
        if parsed.scheme or parsed.netloc or target_text.startswith("#"):
            continue
        if not parsed.path:
            continue

        resolved = (source_file.parent / unquote(parsed.path)).resolve()
        try:
            relative_path = resolved.relative_to(skill_dir)
        except ValueError as exc:
            raise SkillPackageError(
                f"Skill links must stay within the skill directory: {target_text}"
            ) from exc

        if not relative_path.parts or relative_path.parts[0] not in RESOURCE_DIRS:
            raise SkillPackageError(
                f"Local links must target references/ or examples/: {target_text}"
            )
        if not resolved.is_file():
            missing.append(target_text)

    if missing:
        raise SkillPackageError(
            f"Broken local Markdown link(s) in {source_file.relative_to(skill_dir)}: "
            + ", ".join(missing)
        )


def read_skill(skill_dir: Path) -> tuple[str, list[Path], str]:
    """Validate metadata, resources, links, and package-safe file structure."""
    skill_dir = skill_dir.resolve()
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        raise SkillPackageError(f"Missing required file: {skill_file}")

    for candidate in skill_dir.rglob("*"):
        if candidate.is_symlink():
            raise SkillPackageError(
                f"Symlinks are not included in portable skill packages: {candidate}"
            )

    raw = skill_file.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise SkillPackageError("SKILL.md must start with YAML frontmatter.")
    closing = raw.find("\n---\n", 4)
    if closing < 0:
        raise SkillPackageError("SKILL.md has no closing YAML frontmatter delimiter.")

    frontmatter = raw[4:closing]
    fields = _parse_frontmatter(frontmatter)
    skill_name = fields.get("name", "")
    description = fields.get("description", "")

    if not skill_name or not description:
        raise SkillPackageError(
            "YAML frontmatter must include non-empty name and description."
        )
    if len(skill_name) > 64 or not NAME_PATTERN.fullmatch(skill_name):
        raise SkillPackageError(
            "Skill name must be 1–64 lowercase letters or digits, with single hyphens "
            "between segments; it cannot start or end with a hyphen."
        )
    if skill_name != skill_dir.name:
        raise SkillPackageError(
            f"Skill name '{skill_name}' must match directory name '{skill_dir.name}'."
        )
    if len(description) > 1024:
        raise SkillPackageError("Skill description must not exceed 1,024 characters.")
    if XML_TAG_PATTERN.search(description):
        raise SkillPackageError("Skill description must not contain XML tags.")

    license_name = fields.get("license", "")
    if "license" in fields and not license_name:
        raise SkillPackageError("If supplied, the license field must not be empty.")

    compatibility = fields.get("compatibility", "")
    if "compatibility" in fields and not compatibility:
        raise SkillPackageError("If supplied, the compatibility field must not be empty.")
    if len(compatibility) > 500:
        raise SkillPackageError("Compatibility field must not exceed 500 characters.")

    if "allowed-tools" in fields and not fields["allowed-tools"]:
        raise SkillPackageError("If supplied, allowed-tools must not be empty.")

    body = raw[closing + len("\n---\n"):].lstrip()
    if len(body.splitlines()) > 500:
        raise SkillPackageError("Keep the SKILL.md body under 500 lines.")

    _validate_markdown_links(body, skill_file, skill_dir)

    resources: list[Path] = []
    for dirname in RESOURCE_DIRS:
        directory = skill_dir / dirname
        if not directory.exists():
            continue
        for resource in sorted(directory.rglob("*")):
            if resource.is_dir():
                continue
            if resource.suffix.lower() != ".md":
                raise SkillPackageError(
                    f"Only Markdown files are currently packaged from {dirname}/: {resource}"
                )
            resources.append(resource)

    for resource in resources:
        _validate_markdown_links(resource.read_text(encoding="utf-8"), resource, skill_dir)

    if not any(path.relative_to(skill_dir).parts[0] == "references" for path in resources):
        raise SkillPackageError("At least one Markdown reference is required under references/.")

    return raw, resources, body


def build_packages(
    skill_dir: Path,
    output_dir: Path,
    license_file: Path = DEFAULT_LICENSE_FILE,
    notice_file: Path = DEFAULT_NOTICE_FILE,
) -> tuple[Path, Path]:
    """Build a runtime-only ZIP and a combined Markdown Project context."""
    _, resources, body = read_skill(skill_dir)
    skill_dir = skill_dir.resolve()
    license_file = license_file.resolve()

    if not license_file.is_file():
        raise SkillPackageError(f"Missing license file: {license_file}")
    notice_file = notice_file.resolve()
    if not notice_file.is_file():
        raise SkillPackageError(f"Missing notice file: {notice_file}")

    output_dir.mkdir(parents=True, exist_ok=True)
    zip_path = output_dir / f"{skill_dir.name}.zip"
    project_context_path = output_dir / "HONESTLY_PROJECT_CONTEXT.md"

    files = [skill_dir / "SKILL.md", *resources]
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for file_path in files:
            relative = file_path.relative_to(skill_dir).as_posix()
            archive_name = (PurePosixPath(skill_dir.name) / relative).as_posix()
            archive.write(file_path, archive_name)
        archive.write(license_file, (PurePosixPath(skill_dir.name) / "LICENSE").as_posix())
        archive.write(notice_file, (PurePosixPath(skill_dir.name) / "NOTICE").as_posix())

    # Research dossiers are maintainer documentation under docs/research/ and are
    # deliberately not part of an installable Skill or default Project context.
    sections = [
        "# HONESTLY — Full guidance for ChatGPT Projects",
        "> Generated from the canonical HONESTLY Agent Skill, references, and examples. "
        "Maintainer research and evaluation answer keys are not included. Rebuild after changing source files.",
        "",
        "## Core instructions",
        body,
        "",
        "---",
        "",
        "## Supporting resources",
    ]
    for resource in resources:
        section_label = (
            "Reference"
            if resource.relative_to(skill_dir).parts[0] == "references"
            else "Example"
        )
        sections.extend([
            "",
            f"### {section_label}: {resource.relative_to(skill_dir).as_posix()}",
            "",
            resource.read_text(encoding="utf-8").strip(),
        ])

    project_context_path.write_text(
        "\n".join(sections).rstrip() + "\n",
        encoding="utf-8",
    )
    return zip_path, project_context_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill-dir", type=Path, default=DEFAULT_SKILL_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--license-file", type=Path, default=DEFAULT_LICENSE_FILE)
    parser.add_argument("--notice-file", type=Path, default=DEFAULT_NOTICE_FILE)
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Validate metadata and linked resources without writing files.",
    )
    args = parser.parse_args(argv)

    try:
        read_skill(args.skill_dir)
        if args.check_only:
            print(f"Valid Agent Skill: {args.skill_dir}")
            return 0
        zip_path, context_path = build_packages(
            args.skill_dir, args.output_dir, args.license_file, args.notice_file
        )
        print(f"Created: {zip_path}")
        print(f"Created: {context_path}")
        return 0
    except (OSError, UnicodeError, SkillPackageError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
