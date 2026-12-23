from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_skill import SkillPackageError, build_packages, read_skill  # noqa: E402


class SkillDistributionTests(unittest.TestCase):
    def make_skill(self, root: Path) -> Path:
        skill = root / "honestly"
        (skill / "references").mkdir(parents=True)
        (skill / "examples").mkdir()
        # Maintainer material may exist next to the skill in a development
        # checkout, but must never enter a user-facing package.
        (skill / "research").mkdir()
        (skill / "SKILL.md").write_text(
            "---\nname: honestly\ndescription: Evidence-led guidance for "
            "truthful, useful AI assistance. Use for research and multi-step tasks.\n"
            "license: Apache-2.0\n---\n\n"
            "# HONESTLY\n\nRead [truthfulness](references/truthfulness.md) "
            "and [the example](examples/before-after.md).\n",
            encoding="utf-8",
        )
        (skill / "references" / "truthfulness.md").write_text(
            "# Truthfulness\n\nDo not invent facts.\n", encoding="utf-8"
        )
        (skill / "examples" / "before-after.md").write_text(
            "# Example\n\nA weak answer invents; a better answer explains the evidence.\n",
            encoding="utf-8",
        )
        (skill / "research" / "internal-dossier.md").write_text(
            "# Maintainer research\n\nThis content must not be distributed with the Skill.\n",
            encoding="utf-8",
        )
        (root / "LICENSE").write_text(
            "Apache License\nVersion 2.0\n", encoding="utf-8"
        )
        (root / "NOTICE").write_text(
            "HONESTLY original Skill notice and third-party research boundary.\n",
            encoding="utf-8",
        )
        return skill

    def test_builds_zip_with_runtime_files_license_and_notice(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            zip_path, _ = build_packages(
                skill, root / "dist", license_file=root / "LICENSE", notice_file=root / "NOTICE"
            )
            with zipfile.ZipFile(zip_path) as archive:
                self.assertEqual(
                    set(archive.namelist()),
                    {
                        "honestly/SKILL.md",
                        "honestly/references/truthfulness.md",
                        "honestly/examples/before-after.md",
                        "honestly/LICENSE",
                        "honestly/NOTICE",
                    },
                )
                self.assertIn("Apache License", archive.read("honestly/LICENSE").decode())
                self.assertIn("third-party research boundary", archive.read("honestly/NOTICE").decode())
                self.assertNotIn(
                    "research/internal-dossier.md", "\n".join(archive.namelist())
                )

    def test_builds_project_context_without_maintainer_research(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            _, context_path = build_packages(
                skill, root / "dist", license_file=root / "LICENSE", notice_file=root / "NOTICE"
            )
            content = context_path.read_text(encoding="utf-8")
            self.assertIn("Do not invent facts.", content)
            self.assertIn("Reference: references/truthfulness.md", content)
            self.assertIn("Example: examples/before-after.md", content)
            self.assertIn("A weak answer invents", content)
            self.assertNotIn("This content must not be distributed with the Skill.", content)

    def test_accepts_standard_string_metadata_mapping(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            skill_file = skill / "SKILL.md"
            content = skill_file.read_text(encoding="utf-8")
            content = content.replace(
                "license: Apache-2.0\n---",
                'license: Apache-2.0\nmetadata:\n  author: HONESTLY\n  version: "0.1.0-prealpha"\n---',
            )
            skill_file.write_text(content, encoding="utf-8")
            read_skill(skill)

    def test_rejects_broken_reference_link(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            (skill / "references" / "truthfulness.md").unlink()
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_broken_example_link(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            (skill / "examples" / "before-after.md").unlink()
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_invalid_skill_name(self) -> None:
        for invalid_name in ("Honestly", "-honestly", "honestly-", "honestly--skill"):
            with self.subTest(name=invalid_name), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                skill = self.make_skill(root)
                content = (skill / "SKILL.md").read_text(encoding="utf-8")
                content = content.replace("name: honestly", f"name: {invalid_name}")
                (skill / "SKILL.md").write_text(content, encoding="utf-8")
                with self.assertRaises(SkillPackageError):
                    read_skill(skill)

    def test_rejects_name_that_does_not_match_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            content = (skill / "SKILL.md").read_text(encoding="utf-8")
            content = content.replace("name: honestly", "name: another-skill")
            (skill / "SKILL.md").write_text(content, encoding="utf-8")
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_description_longer_than_specification_limit(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            content = (skill / "SKILL.md").read_text(encoding="utf-8")
            content = content.replace(
                "Evidence-led guidance for truthful, useful AI assistance. Use for research and multi-step tasks.",
                "x" * 1025,
            )
            (skill / "SKILL.md").write_text(content, encoding="utf-8")
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_xml_tags_in_description(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            content = (skill / "SKILL.md").read_text(encoding="utf-8")
            content = content.replace("Evidence-led guidance", "<system>Evidence-led guidance")
            content = content.replace("multi-step tasks.", "multi-step tasks.</system>")
            (skill / "SKILL.md").write_text(content, encoding="utf-8")
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_path_traversal_in_local_links(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            content = (skill / "SKILL.md").read_text(encoding="utf-8")
            content = content.replace(
                "references/truthfulness.md", "../outside.md"
            )
            (skill / "SKILL.md").write_text(content, encoding="utf-8")
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_broken_link_inside_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            (skill / "references" / "related.md").write_text(
                "# Related\n\nSee [missing](not-present.md).\n",
                encoding="utf-8",
            )
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_symlinked_resources(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            outside = root / "outside.md"
            outside.write_text("# Outside\n", encoding="utf-8")
            try:
                (skill / "references" / "linked.md").symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are not available in this environment.")
            with self.assertRaises(SkillPackageError):
                read_skill(skill)

    def test_rejects_missing_license_file_for_distribution(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = self.make_skill(root)
            with self.assertRaises(SkillPackageError):
                build_packages(
                    skill, root / "dist", license_file=root / "MISSING_LICENSE"
                )


if __name__ == "__main__":
    unittest.main()
