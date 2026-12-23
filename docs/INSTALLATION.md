# Install HONESTLY

**Project status:** Publicly published pre-alpha project; the source repository became public on 23 December 2026. No tagged GitHub Release or stable version has been created yet. These are documented installation instructions, not proof of a tested integration. Only the Claude web-app browser installation and basic invocation path have been smoke-tested; other host surfaces remain untested. No behavioral improvement is claimed.

## Before you begin

The easiest option is to download the current Skill ZIP from the [latest successful package-validation workflow](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml) until a tagged GitHub Release is available.

- **honestly.zip** is the portable Skill package for applications that support Skill ZIP uploads.
- **HONESTLY_PROJECT_CONTEXT.md** is a single-file fallback for ChatGPT Projects.
- The repository's **Code → Download ZIP** download is the full source repository. It is not the same as honestly.zip.

The current GitHub Actions artifact contains the distributable files, including `honestly.zip`, `HONESTLY_PROJECT_CONTEXT.md`, and `SHA256SUMS.txt`. GitHub Actions artifacts are temporary and expire automatically; download the current build before it expires. No tagged GitHub Release has been created yet.

The Skill's source folder is:

    .agents/skills/honestly/
    ├── SKILL.md
    ├── references/
    └── examples/

Keep the complete honestly folder together. Do not install only SKILL.md, because it links to supporting files.

## Choose your platform

| If you use… | Follow this section |
|---|---|
| ChatGPT personal account | [ChatGPT Project](#1-chatgpt-project-personal-accounts) or [Custom Instructions](#custom-instructions-short-summary) |
| Eligible ChatGPT workspace | [ChatGPT native Skills](#2-chatgpt-native-skills-eligible-workspaces) |
| Codex local | [Codex](#3-codex-desktop-app-cli-or-ide) |
| Codex Cloud | [Codex Cloud](#4-codex-cloud-remote-tasks) |
| Claude chat or Desktop | [Claude chat](#5-claude-chat-or-desktop) |
| Claude Code | [Claude Code](#6-claude-code) |
| Claude Cowork | [Claude Cowork](#7-claude-cowork-and-cloud-sessions) |
| Claude API | [Claude API](#8-claude-api-developers-only) |
| Google Antigravity App | [Antigravity App](#9-google-antigravity-app) |
| Antigravity Remote Agents / Web / Mobile | [Remote access](#9-google-antigravity-app) |
| Google Antigravity CLI | [Antigravity CLI](#10-google-antigravity-cli) |
| Google Antigravity IDE | [Antigravity IDE](#11-google-antigravity-ide) |
| Another AI tool | [Other compatible tools](#12-other-agent-skills-compatible-tools) |

---

## 1. ChatGPT Project (personal accounts)

Use this option if you have a personal ChatGPT account. It works through Project instructions and a source file; it is **not** a native Skill installation.

1. Download **HONESTLY_PROJECT_CONTEXT.md** from the latest [GitHub Release](https://github.com/chrisdev5341/Honestly/releases).
2. In ChatGPT, create a new Project. Name it **HONESTLY**.
3. Open the Project and upload HONESTLY_PROJECT_CONTEXT.md as a source file.
4. Open [Project instructions](CHATGPT_PROJECT_INSTRUCTIONS.md) in this repository.
5. Copy the complete contents of that file.
6. In your Project, open **••• → Project settings**.
7. Paste the copied text into **Instructions**, then save.
8. Start a new chat inside the Project.
9. Ask: "Summarize the HONESTLY instructions and tell me which source file you can access."

The full guidance applies inside this Project only. It does not automatically apply to ordinary chats outside the Project.

**If you cannot find Project settings:** Open the Project itself, not a regular chat. Look for its menu near the Project name.

Official guide: [Projects in ChatGPT](https://help.openai.com/en/articles/10169521).

### Custom Instructions (short summary)

Use this option when you want a brief HONESTLY preference in your regular ChatGPT chats. It is **not a full Skill installation**: it does not attach the detailed reference files or load the complete HONESTLY package.

1. Open ChatGPT **Settings → Personalization**.
2. Select **Custom Instructions**. On mobile, open **Customize ChatGPT**.
3. Enable customization if ChatGPT asks you to.
4. Paste this short summary:

   > Follow HONESTLY: prioritize evidence; distinguish facts, assumptions, inferences, and unknowns; correct material errors; challenge unsupported assumptions respectfully; use relevant context that is actually available; communicate clearly; use tools only when they materially help. Never invent sources, memory, access, or completed actions.

5. Save your changes.

These instructions apply across your chats, but they are a compact preference layer. Use a ChatGPT Project when you want the complete HONESTLY context file and reference material.

Official guide: [ChatGPT Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions).

## 2. ChatGPT native Skills (eligible workspaces)

OpenAI currently documents Skills for eligible Business, Enterprise, Healthcare, and Edu workspaces. Availability depends on workspace settings. A personal paid subscription does not automatically provide native Skill upload.

1. Download **honestly.zip** from [GitHub Releases](https://github.com/chrisdev5341/Honestly/releases).
2. Open ChatGPT.
3. Select **Plugins** in the sidebar.
4. Open **Plugin Directory → Skills**.
5. Select **Add → Upload from your computer**.
6. Choose honestly.zip.
7. Review any upload scan or warning.
8. Install or enable HONESTLY.
9. Start a new chat and select HONESTLY when the Skill selector is available, or ask a task that matches the Skill.

**If you cannot see Skills:** Your workspace may not be eligible, Skills may not have rolled out to your account, or an administrator may have disabled them. Use the Project method above instead.

Official guide: [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

## 3. Codex (desktop app, CLI, or IDE)

Codex discovers repository Skills from .agents/skills/. HONESTLY is already stored in that location in this repository.

### Easiest method: open the repository

1. Download the repository using **Code → Download ZIP**, or clone it with Git.
2. Extract the ZIP file.
3. Open the extracted repository's top-level folder in Codex. It must be the folder that contains .agents.
4. Start or reload the Codex session.
5. In Codex CLI or the IDE extension, enter /skills to inspect discovered Skills.
6. Start a task with $honestly to request HONESTLY explicitly.

Example prompt: **$honestly Review this plan for unsupported assumptions, risks, and missing steps.**

### Install for all local projects (optional)

Copy the complete folder .agents/skills/honestly/ into your personal ~/.agents/skills/honestly/ directory. This is an advanced, user-level installation and is not required if you open the HONESTLY repository itself.

**If Codex does not find it:**

- Confirm you opened the repository root, not the inner Skill folder.
- Confirm the file path ends with .agents/skills/honestly/SKILL.md.
- Restart or reload the Codex session.
- Run /skills again and invoke $honestly explicitly.

Official guide: [Agent Skills in Codex](https://developers.openai.com/codex/skills).

## 4. Codex Cloud — remote tasks

Codex Cloud tasks use a repository attached to the task. They cannot use a Skill that exists only on your local computer.

1. Confirm that the GitHub repository attached to the cloud task contains the file .agents/skills/honestly/SKILL.md.
2. Start a Codex Cloud task using that repository.
3. Ask the task to use HONESTLY explicitly when the interface supports skill mentions.
4. Check the task output to confirm that the Skill was discovered and used.

The GitHub repository must be accessible to the account running the task. Cloud access depends on your Codex plan and workspace settings.

Official guide: [Agent Skills in Codex](https://developers.openai.com/codex/skills).

## 5. Claude chat or Desktop

Claude supports custom Skill uploads on eligible Free and paid plans when code execution and file creation are enabled.

1. Download honestly.zip from [Releases](https://github.com/chrisdev5341/Honestly/releases).
2. Open [claude.ai/plugins](https://claude.ai/plugins), or select **Plugins** in the Claude sidebar.
3. Select **Add → Upload plugin**.
4. Choose honestly.zip.
5. Find HONESTLY in your plugins or Skills list.
6. Enable it.
7. Start a new chat and give Claude a task that matches the Skill.

Some accounts may show the older route: **Customize → Skills → + → Create skill → Upload a skill**.

**If upload is unavailable:** Check that **Code execution and file creation** is enabled. On Team or Enterprise, an administrator may need to enable Skills in the organization settings.

Official guide: [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## 6. Claude Code

Claude Code uses filesystem-based Skills. Its project-level folder is different from the shared Agent Skills folder used by Codex and Antigravity.

1. Download and extract the repository ZIP, or clone the repository.
2. Open the repository folder in your file manager.
3. Copy the complete folder .agents/skills/honestly/.
4. In the same project, create a folder named .claude/skills/ if it does not exist.
5. Paste the copied folder inside it.
6. Check that the final path is .claude/skills/honestly/SKILL.md.
7. Open the project in Claude Code.
8. Type /skills to check discovery, then invoke /honestly.

For a personal installation across projects, put the folder in ~/.claude/skills/honestly/ instead.

**Important:** Copy the complete honestly folder, including references and examples. Copying only SKILL.md breaks its supporting-file links.

**If Claude Code does not find it:** Check the folder spelling and path, restart the session, and run /skills again.

Official guide: [Claude Code Skills](https://code.claude.com/docs/en/skills).

## 7. Claude Cowork and cloud sessions

Cowork and cloud sessions do not automatically read a Skill that exists only on your computer.

1. Upload and enable honestly.zip in your Claude account using the [Claude chat steps](#5-claude-chat-or-desktop).
2. Open Cowork or the cloud session using the same account.
3. Check that HONESTLY is enabled for the session.
4. Start a task that should use the Skill.

Do not rely only on a local .claude/skills/ folder for a cloud session. Account-synced Skills are the clearest route across Claude surfaces.

Official guide: [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## 8. Claude API — developers only

This is an API integration, not an upload into a normal Claude chat.

1. Read Anthropic's [Agent Skills API guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
2. Upload the custom Skill using the Skills API endpoint and keep the returned Skill ID.
3. In a Messages API request, enable the Code Execution tool and include the Skill ID in the container's Skills configuration.
4. Test with a small request and confirm that the Skill loads.

The API Skill runs in Anthropic's code-execution container. It does not automatically have network access or permission to install packages. This route is for developers who already use the Claude API.

## 9. Google Antigravity App

### Use HONESTLY in one project

1. Download the repository using **Code → Download ZIP**, or clone it with Git.
2. Extract the ZIP.
3. Open the extracted repository's top-level folder as the workspace in Antigravity App.
4. Confirm the workspace contains .agents/skills/honestly/SKILL.md.
5. Start an agent conversation.
6. Type /honestly to invoke it, or describe a relevant task and let Antigravity select the Skill.
7. Check the Skill pill in the conversation to confirm it was invoked.

### Install it globally (optional)

Place the complete Skill folder in either:

- ~/.gemini/config/skills/honestly/ — Antigravity's global configuration directory.
- ~/.agents/skills/honestly/ — shared Agent Skills directory.

**Remote Agents, Web, and Mobile:** A Skill stored only on your computer is not available in a remote session. Commit the workspace Skill folder to the GitHub repository attached to the remote task, or upload it as a personal Skill through **Customizations → Skills**. Make sure the remote session uses the repository or account where HONESTLY is installed.

**If it does not appear:** Confirm that the folder is directly inside skills/, that it contains SKILL.md, and that the correct workspace is open. Check the Customizations view.

Official guide: [Agent Skills in Antigravity](https://antigravity.google/docs/skills/).

## 10. Google Antigravity CLI

1. Download and extract the repository ZIP, or clone the repository.
2. Open the repository's top-level folder in a terminal.
3. Confirm that .agents/skills/honestly/SKILL.md exists.
4. Start the Antigravity CLI.
5. Type /honestly to invoke the Skill.
6. If you added or changed the Skill while the CLI was running, type /skills reload.
7. To inspect customization discovery, type /agy-customizations.

The CLI supports workspace .agents/skills/ and global locations including ~/.gemini/config/skills/ and ~/.agents/skills/. It also supports additional CLI-specific locations; see Google's documentation before using a legacy path.

**If the Skill is missing:** Check the workspace root, verify the SKILL.md path, then run /skills reload or restart the CLI.

Official guide: [Agent Skills in Antigravity](https://antigravity.google/docs/skills/).

## 11. Google Antigravity IDE

1. Download and extract the repository ZIP, or clone the repository.
2. Open the repository's top-level folder as the IDE workspace.
3. Confirm that .agents/skills/honestly/SKILL.md exists.
4. Open the agent side panel.
5. Open **Customizations** and check whether HONESTLY appears.
6. Start a conversation and invoke /honestly, if available.

For a global installation, the documented IDE location is ~/.gemini/config/skills/honestly/.

**If it is missing:** Check that the Skill folder is inside the open workspace and inspect the Customizations view.

Official guide: [Agent Skills in Antigravity](https://antigravity.google/docs/skills/).

## 12. Other Agent Skills-compatible tools

HONESTLY follows the open [Agent Skills specification](https://agentskills.io/specification). This does not mean every AI application supports it or uses the same folder path.

1. Check the application's official documentation for Agent Skills support.
2. Find the exact folder path required by that application.
3. Download honestly.zip from [GitHub Releases](https://github.com/chrisdev5341/Honestly/releases).
4. Extract the ZIP. It contains a folder named honestly.
5. Put the complete folder in the location documented by the application.
6. Confirm that the application discovers SKILL.md.
7. Run a small test task and verify that HONESTLY was loaded.

**If your application is not listed or the Skill is not found:**

- Do not guess a folder path.
- Check whether the application supports the Agent Skills format.
- Check whether it requires a restart, reload, or explicit invocation.
- Open an [installation help issue](https://github.com/chrisdev5341/Honestly/issues/new?template=installation_help.yml) and include the application name, version, operating system, and the step that failed. Do not include passwords, API keys, private conversations, or personal information.

## Build and validate the package (maintainers only)

Most users do **not** need Python and should download the release files. This section is for maintainers who edit the source repository.

From the repository root, run:

    python scripts/package_skill.py

The script uses Python's standard library and creates:

- dist/honestly.zip — the Skill entry point, runtime references, examples, and license.
- dist/HONESTLY_PROJECT_CONTEXT.md — the same runtime guidance combined into one file for a ChatGPT Project.

Research dossiers and evaluation answer material are deliberately excluded.

To validate without creating packages:

    python scripts/package_skill.py --check-only
    python -m unittest discover -s tests -p 'test_skill_distribution.py' -v

Do not commit the generated dist/ directory. Rebuild the packages after changing the canonical Skill.

## What is and is not included

| Item | In the public repository | In honestly.zip |
|---|---:|---:|
| SKILL.md | Yes | Yes |
| Runtime references | Yes | Yes |
| Runtime examples | Yes | Yes |
| Apache-2.0 license copy | Yes | Yes |
| Project copyright and third-party NOTICE | Yes | Yes |
| Research dossiers | Yes | No |
| Evaluation cases and rubrics | Yes | No |
| Packaging script and tests | Yes | No |
| Repository templates and CI | Yes | No |

The complete repository is the inspectable project. The Skill ZIP is intentionally small and contains only the runtime material, the Apache-2.0 license text, and the project NOTICE.

## Official platform documentation

Platform menus and availability change. Check these sources if a step looks different:

- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [ChatGPT Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)
- [ChatGPT Projects](https://help.openai.com/en/articles/10169521)
- [Codex Skills](https://developers.openai.com/codex/skills)
- [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Claude Code Skills](https://code.claude.com/docs/en/skills)
- [Claude API Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Antigravity Skills](https://antigravity.google/docs/skills/)
- [Agent Skills specification](https://agentskills.io/specification)
