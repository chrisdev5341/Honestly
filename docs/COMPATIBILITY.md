# Platform compatibility and test status

**Status date:** December 23, 2026  
**Project stage:** Publicly published pre-alpha project; repository public since 23 December 2026; no tagged GitHub Release yet

This page separates three different things:

1. **Format compatibility:** the Skill uses the open Agent Skills folder format.
2. **Documented installation:** the host's official documentation describes a way to load that format or upload a Skill.
3. **Tested behavior:** a maintainer has installed HONESTLY in that exact host surface and completed a recorded smoke test.

A documented installation path is not a successful integration test. A Claude web-browser installation smoke test has now passed. No host has yet undergone a controlled behavioral-efficacy evaluation.

## Compatibility matrix

| Host and surface | Documented installation route | Discovery or invocation | HONESTLY smoke test |
|---|---|---|---|
| ChatGPT Custom Instructions | Add a short summary in Settings → Personalization; available across personal plans | Account-wide preference instructions | Not tested |
| ChatGPT Projects | Upload the generated project context file and add Project Instructions | Project-scoped context | Not tested |
| ChatGPT native Skills | Upload honestly.zip in an eligible Business, Enterprise, Healthcare, or Edu workspace, subject to settings | Skill selector or automatic selection | Not tested |
| Codex desktop app | Open the repository containing .agents/skills/honestly/ | Host skill discovery; explicit invocation where available | Not tested |
| Codex CLI and IDE | Repository .agents/skills/ or user ~/.agents/skills/ | /skills and $honestly | Not tested |
| Codex Cloud | Commit the Skill into the repository attached to the cloud task | Cloud task discovery and invocation | Not tested |
| Claude chat (web browser) | Upload honestly.zip as a custom Skill through Customize → Skills | Enable the uploaded Skill; invoke it in a new chat | Passed — 23 Dec 2026 smoke test |
| Claude Desktop | Upload honestly.zip as a custom Skill | Automatic selection when enabled and relevant | Not tested |
| Claude Code | Copy the Skill folder to project .claude/skills/honestly/ or user ~/.claude/skills/honestly/ | /skills and /honestly | Not tested |
| Claude Cowork / cloud sessions | Upload and enable the account Skill in Claude | Account-synced Skill | Not tested |
| Claude API | Upload through the Skills API and reference the returned Skill ID in a supported API request | API request configuration | Not tested |
| Google Antigravity App | Workspace .agents/skills/ or documented global Skill folder | Automatic selection or /honestly | Not tested |
| Google Antigravity CLI | Workspace .agents/skills/ or supported global locations | /honestly; /skills reload after changes | Not tested |
| Google Antigravity IDE | Workspace .agents/skills/ or documented IDE global folder | Customizations view and supported invocation | Not tested |
| Antigravity Remote Agents / Web / Mobile | Commit the Skill into the attached GitHub repository or upload a personal Skill through Customizations → Skills | Remote repository Skill or account Skill | Not tested |
| Other Agent Skills hosts | Install the extracted honestly/ folder at the host's documented location | Host-specific | Not tested |

## Important limitations

- The Agent Skills format makes the Skill folder portable. It does not make discovery, activation, tools, permissions, memory, or runtime behavior identical across hosts.
- ChatGPT Custom Instructions are a compact preference layer, not a full Skill. A standard ChatGPT Project can supply the complete context file and project instructions, but it is not a native Skill and does not apply to chats outside that Project.
- Native ChatGPT Skills depend on eligible workspace access and administrator settings. A personal subscription should not be assumed to provide the native Skills uploader.
- Codex desktop, CLI, IDE, and Cloud are separate surfaces. A local file is not assumed to be mounted into a Cloud task.
- Claude chat uploads, Claude Code filesystem Skills, Cowork account Skills, and API Skills use different loading mechanisms.
- Antigravity App, CLI, and IDE have distinct documented discovery paths. Do not assume a global path supported by one surface is supported by all three. Remote Agents, Web, and Mobile cannot read a Skill that exists only on the user's local computer.
- The package validator checks files, metadata, links, and distribution contents. It does not prove that a host loaded the Skill or that model behavior improved.
- A behavioral claim requires a controlled comparison with and without HONESTLY on the same host and model, with the test conditions recorded.

## Host smoke-test record

### Claude web app — passed

- **Date:** 23 December 2026.
- **Surface:** Claude in a web browser (not Claude Desktop, Claude Code, Cowork, or the API).
- **Installation:** Uploaded `honestly.zip` through Claude's Skills interface and enabled the Skill.
- **Result:** The maintainer reports that HONESTLY installed and worked in a test conversation.
- **Model/version:** Not recorded.
- **Browser/operating-system versions:** Not recorded.
- **Scope:** This confirms one successful installation and basic invocation path. It is not a controlled A/B evaluation and does not establish behavioral improvement.

When a maintainer tests another host, add a dated record here with:

- Host and exact surface (for example, Antigravity App rather than only "Antigravity").
- Application version and operating system.
- Model/version, if visible.
- Installation route and Skill version or source commit.
- How discovery was confirmed.
- A short test task and whether the expected references loaded.
- Observed failures, limitations, and follow-up work.

Do not mark a host as tested based only on the fact that its documentation supports Agent Skills.

## Official platform documentation

- [OpenAI Help: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [OpenAI Help: Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects)
- [OpenAI Help: Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)
- [OpenAI Codex: Agent Skills](https://developers.openai.com/codex/skills)
- [Anthropic Help: Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Anthropic: Claude Code Skills](https://code.claude.com/docs/en/skills)
- [Anthropic: Agent Skills API](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Google: Agent Skills in Antigravity](https://antigravity.google/docs/skills/)
- [Google: Antigravity customization discovery](https://antigravity.google/docs/customization-discovery/)
- [Agent Skills specification](https://agentskills.io/specification)
