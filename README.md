# HONESTLY

**The Intelligence Integrity Framework**  
*An evidence-informed behavioral framework for AI assistants.*

**More honest answers. Clearer thinking. More useful AI assistance.**

HONESTLY is an experimental, pre-alpha Agent Skill and behavioral framework. The source repository was publicly published on 23 December 2026. No tagged GitHub Release has been created yet. It is designed to guide how AI assistants think, communicate, handle uncertainty, and use information. It encourages assistants to be truthful, accountable, context-aware, critical, creative, clear, and genuinely helpful.

You can use HONESTLY in two ways: install it as an **Agent Skill** in a compatible AI application, or apply its guidance directly in a **regular chatbot**. You can benefit from HONESTLY without needing a specific AI platform or a dedicated Skills feature.

Whether you use ChatGPT, Claude, Codex, Google Antigravity, or another compatible assistant, HONESTLY provides guidance for how the AI approaches your questions and tasks.

It is not a new AI model, a software safety layer, or a guarantee of correct answers. Its effect depends on the host application, model, available context, tools, and permissions.

## Install HONESTLY

You can install HONESTLY as an Agent Skill or use its guidance directly in a regular chatbot. Choose the platform you use below. You do not need programming experience for the regular chatbot installation methods.

Before installing, it helps to understand the difference between the available downloads:

- **Full repository:** The complete HONESTLY project. It includes the actual Skill, documentation, research, examples, tests, and other project files. Download this when you need the Skill's folder structure.
- **HONESTLY Skill (\`honestly.zip\`):** A smaller package containing the files needed to install and use the Skill. Choose this when an application asks you to upload a Skill.
- **Context file:** A file containing HONESTLY guidance for use in a regular chatbot. It is an alternative to installing a native Skill.

### Contents

1. [Quick download — for experienced users](#quick-download-for-experienced-users)
2. [Claude — chat and Claude Desktop](#claude-chat-and-claude-desktop)
3. [Claude Code](#claude-code)
4. [Claude Cowork and cloud sessions](#claude-cowork-and-cloud-sessions)
5. [Claude API](#claude-api)
6. [ChatGPT — native Skills](#chatgpt-native-skills)
7. [ChatGPT — Projects](#chatgpt-projects)
8. [ChatGPT — Custom Instructions](#chatgpt-custom-instructions)
9. [Google Antigravity — App](#google-antigravity-app)
10. [Google Antigravity — CLI](#google-antigravity-cli)
11. [Google Antigravity — IDE](#google-antigravity-ide)
12. [Codex — desktop app, CLI or IDE](#codex-desktop-app-cli-or-ide)
13. [Codex Cloud](#codex-cloud)
14. [Other compatible AI tools](#other-agent-skills-compatible-tools)

---

### Quick download — for experienced users

Already know how Agent Skills work? Here is the quickest way to get HONESTLY:

1. Open [GitHub Releases](https://github.com/chrisdev5341/Honestly/releases) and download \`honestly.zip\` if a packaged release is available.
2. Alternatively, open the [HONESTLY repository](https://github.com/chrisdev5341/Honestly) and select **Code → Download ZIP**.
3. Extract the downloaded ZIP file. If you downloaded the full repository, open the \`.agents/skills/honestly/\` folder.
4. Copy the complete \`honestly\` folder into the Skill directory used by your AI application, if it requires a local Skill folder.

**What's the difference?**

| Download | What you get | When to use it |
| --- | --- | --- |
| \`honestly.zip\` | The actual Skill and its supporting files | When uploading a Skill directly into an AI application |
| **Code → Download ZIP** | The complete repository, including the Skill, research, and documentation | When installing from a local folder or exploring the project |

You do not need the full repository just to use the Skill.

---

### Claude — chat and Claude Desktop

**What this does:** Adds HONESTLY to Claude as an installed Skill. You can then enable it and ask Claude to use it in your conversations.

**Which download do you need?**

Use \`honestly.zip\` from the [latest successful GitHub Actions package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml). This contains the Skill and its supporting files, ready for upload.

The full repository is a much larger download containing the Skill plus research, documentation, and tests. You do not need all those additional files to install HONESTLY in Claude.

1. **Download HONESTLY:** Open the [latest successful package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml), download the outer Actions artifact, extract it, and use the inner \`honestly.zip\`.
2. **Open Claude:** Go to [claude.ai/plugins](https://claude.ai/plugins) or open Claude and select **Plugins**.
3. **Upload the Skill:** Select **Add → Upload plugin**. Some accounts show **Customize → Skills → Upload a skill** instead.
4. **Choose the file:** Find \`honestly.zip\` in your Downloads folder and select it.
5. **Install:** Follow the instructions on screen and enable HONESTLY in your Skills list.
6. **Start using it:** Open a new chat and ask Claude to use HONESTLY for your task.

**Example:** "Use HONESTLY to review my idea and identify any weak assumptions."

**Can't upload the file?** Make sure **Code execution and file creation** is enabled. Some workspaces also require administrator approval.

Official guide: [Use Skills in Claude](https://support.anthropic.com/en/articles/12512180-use-skills-in-claude).

### Claude Code

**What this does:** Adds HONESTLY to Claude Code so you can use it while working on coding and other projects.

**Which download do you need?**

For this installation, download the **full repository** through **Code → Download ZIP**. You need to access the folder \`.agents/skills/honestly/\` inside it.

The repository already contains the actual Skill. You do not need to install or copy all the research and documentation. You only need the complete \`honestly\` folder.

You can also use the smaller \`honestly.zip\` package if it contains the same Skill folder and supporting files in a format you can extract and copy.

1. **Download the repository:** Open the [HONESTLY repository](https://github.com/chrisdev5341/Honestly) and select **Code → Download ZIP**.
2. **Extract the ZIP:** Open your Downloads folder. On Windows, right-click the ZIP file and select **Extract All**. On Mac, double-click the ZIP file.
3. **Find HONESTLY:** Open the extracted folder, then open \`.agents\` → \`skills\` → \`honestly\`.
4. **Copy the folder:** Copy the complete \`honestly\` folder. This is the folder containing \`SKILL.md\`, \`references\`, and \`examples\`.
5. **Open your project:** Find the folder of the project you want to use HONESTLY in. This is the main folder containing your project files.
6. **Create the Skill location:** Inside your project, create \`.claude\` → \`skills\` if these folders do not already exist.
7. **Paste HONESTLY:** Put the copied \`honestly\` folder inside \`skills\`. The final location should be \`.claude/skills/honestly/SKILL.md\`.
8. **Check the installation:** Open your project in Claude Code and type \`/skills\` to see whether HONESTLY appears.
9. **Use it:** Type \`/honestly\` when starting a task.

**Important:** Copy the entire \`honestly\` folder, not just \`SKILL.md\`. The other files contain additional guidance used by the Skill.

For use across all your projects, you can instead install the folder in \`~/.claude/skills/honestly/\`.

Official guide: [Claude Code Skills](https://code.claude.com/docs/en/skills).

### Claude Cowork and cloud sessions

**What this does:** Makes HONESTLY available in Claude Cowork and other supported online sessions.

A Skill saved only on your computer is not automatically available in an online session.

**Which download do you need?**

Use \`honestly.zip\` from the [latest successful GitHub Actions package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml), just as you would for normal Claude chats. It contains the Skill that you upload to your Claude account.

The full repository contains the same Skill inside a larger collection of project files. You do not need to download the entire repository for this method.

1. **Install HONESTLY in Claude:** Follow the [Claude installation steps](#claude-chat-and-claude-desktop) above.
2. **Open Cowork:** Start Claude Cowork or the cloud session you want to use.
3. **Check your account:** Make sure you are signed in with the same Claude account.
4. **Enable the Skill:** Open your Skills list and check that HONESTLY is enabled.
5. **Start working:** Open a task and ask Claude to use HONESTLY.

**Important:** Installing HONESTLY only in a local folder on your computer is not enough for a cloud session.

### Claude API

**What this does:** Adds HONESTLY to an application that communicates with Claude through its API. This option is intended for developers.

**Which download do you need?**

Use the actual HONESTLY Skill package or the Skill folder inside the full repository. The Skill package contains the instructions and supporting files that you upload through the API.

The full repository also contains the Skill, but includes additional research, documentation, and tests that are not needed for the API installation.

1. Open Anthropic's [Agent Skills API guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
2. Follow the guide to upload your HONESTLY Skill and save the Skill ID you receive.
3. Create a Messages API request and enable the Code Execution tool.
4. Add your Skill ID to the container's Skills configuration.
5. Send a test request and check that HONESTLY loads correctly.

The API Skill runs in Anthropic's code-execution container. It does not automatically have internet access or permission to install packages.

---

### ChatGPT — native Skills

**What this does:** Installs HONESTLY directly as a Skill in ChatGPT. You can enable it and use it in your conversations.

Native ChatGPT Skills are available only in eligible Business, Enterprise, Healthcare, and Edu workspaces, subject to administrator settings.

**Which download do you need?**

Use \`honestly.zip\` from the [latest successful GitHub Actions package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml). This is the smaller package containing the actual Skill and its supporting files.

The full repository contains much more than the Skill, such as research, documentation, and tests. You do not need those additional files for a native Skill upload.

1. **Download HONESTLY:** Open the [latest successful package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml), download the outer Actions artifact, extract it, and use the inner \`honestly.zip\`.
2. **Open ChatGPT:** Go to ChatGPT and select **Plugins** in the sidebar.
3. **Find Skills:** Open **Plugin Directory → Skills**.
4. **Upload HONESTLY:** Select **Add → Upload from your computer**.
5. **Choose the file:** Find \`honestly.zip\` in your Downloads folder and select it.
6. **Install:** Follow the instructions on screen and install or enable HONESTLY.
7. **Start using it:** Open a new chat. Select HONESTLY when available, or ask ChatGPT to use it.

**Can't find Skills?** Your account or workspace might not support native Skills. You can still use HONESTLY through a Project or Custom Instructions below.

Official guide: [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

### ChatGPT — Projects

**What this does:** Lets you use the complete HONESTLY guidance in ChatGPT, even if your account does not support native Skills.

A Project is a separate workspace in ChatGPT. You add HONESTLY's instructions and files once, and then use them in conversations inside that Project.

**Which download do you need?**

For this method, use \`HONESTLY_PROJECT_CONTEXT.md\` from the [latest successful GitHub Actions package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml).

This is a context file specifically prepared for use in a regular chatbot. It is not the same as \`honestly.zip\`, which is intended for installing the Skill.

The full repository contains both the project documentation and the Skill, but you only need the context file and the Project instructions for this method.

1. **Download the context file:** Open the [latest successful package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml), download the outer Actions artifact, and extract \`HONESTLY_PROJECT_CONTEXT.md\`.
2. **Create a Project:** Open ChatGPT and select **Projects → New Project**.
3. **Name it:** Enter **HONESTLY** and open your new Project.
4. **Upload the file:** Find the Project's files or sources section and upload \`HONESTLY_PROJECT_CONTEXT.md\` from your Downloads folder.
5. **Open the instructions:** Visit the [Project instructions file](docs/CHATGPT_PROJECT_INSTRUCTIONS.md).
6. **Copy the instructions:** Open the file, select all its text, and copy it.
7. **Add the instructions:** Return to your Project, open **Instructions**, and paste the copied text.
8. **Save:** Save your changes and start a new chat inside the HONESTLY Project.
9. **Test it:** Ask ChatGPT: "Summarize the HONESTLY guidance and tell me which source file you can access."

HONESTLY now applies to chats inside this Project. It does not automatically apply to chats outside it.

Official guide: [Projects in ChatGPT](https://help.openai.com/en/articles/10169521).

### ChatGPT — Custom Instructions

**What this does:** Adds a short version of HONESTLY to your normal ChatGPT settings. This is the easiest way to use some of HONESTLY's principles across your chats without installing a Skill or creating a Project.

**Which download do you need?**

You do not need \`honestly.zip\` or the full repository for this method. Custom Instructions use a short text summary that you paste directly into ChatGPT.

This is not a Skill installation. It is a way of applying a small part of HONESTLY's guidance to your regular chatbot settings.

1. **Open settings:** Open ChatGPT, select your profile, and go to **Settings → Personalization**.
2. **Find Custom Instructions:** Select **Custom Instructions**. On mobile, this may be called **Customize ChatGPT**.
3. **Enable customization:** Turn on customization if ChatGPT asks you to.
4. **Copy this text:**

   > Follow HONESTLY: prioritize evidence; distinguish facts, assumptions, inferences, and unknowns; correct material errors; challenge unsupported assumptions respectfully; use relevant context that is actually available; communicate clearly; use tools only when they materially help. Never invent sources, memory, access, or completed actions.

5. **Paste the text:** Return to ChatGPT and paste it into the Custom Instructions field.
6. **Save:** Save your settings.

That's it. ChatGPT will now use these HONESTLY preferences across your chats.

Custom Instructions are available on all ChatGPT plans. They provide a shorter version of HONESTLY, not the complete Skill.

Official guide: [ChatGPT Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions).

---

### Google Antigravity — App

**What this does:** Adds HONESTLY to the Google Antigravity desktop application so its AI agent can use the Skill while working on your projects.

**Which download do you need?**

For this installation, download the **full repository** through **Code → Download ZIP**. Antigravity needs access to the \`.agents/skills/honestly/\` folder inside the repository.

The full repository includes the Skill as well as documentation, research, and other project files. You only need the \`honestly\` folder for the Skill itself.

The smaller \`honestly.zip\` package is intended for direct Skill uploads. Use the full repository here because you need its folder structure.

1. **Download the repository:** Open the [HONESTLY repository](https://github.com/chrisdev5341/Honestly) and select **Code → Download ZIP**.
2. **Extract the ZIP:** Open your Downloads folder. On Windows, right-click the ZIP file and select **Extract All**. On Mac, double-click it.
3. **Open Antigravity:** Start the Antigravity application.
4. **Open HONESTLY:** Select **Open Folder** or the equivalent workspace option and choose the extracted HONESTLY repository folder. Choose the main folder, not the smaller \`honestly\` folder inside \`.agents\`.
5. **Check the files:** Make sure the folder contains \`.agents/skills/honestly/SKILL.md\`.
6. **Start a conversation:** Open a new agent conversation.
7. **Use HONESTLY:** Type \`/honestly\` or ask a question that lets Antigravity select the Skill.

**Want HONESTLY in every workspace?** Copy the complete \`honestly\` folder into \`~/.gemini/config/skills/honestly/\` or \`~/.agents/skills/honestly/\`.

**Using Remote Agents, Web, or Mobile?** A Skill saved only on your computer cannot automatically be accessed remotely. Add the Skill folder to the GitHub repository used by the remote task, or upload it as a personal Skill through **Customizations → Skills**.

Official guide: [Agent Skills in Antigravity](https://antigravity.google/docs/skills/).

### Google Antigravity — CLI

**What this does:** Lets you use HONESTLY from the Antigravity command line. This option is mainly for people who work with terminals.

**Which download do you need?**

Download the **full repository** through **Code → Download ZIP**. It contains the \`.agents/skills/honestly/\` folder that Antigravity needs to find the Skill.

The full repository also includes documentation and research files. You only need the \`honestly\` folder inside \`.agents/skills/\` to use the Skill.

1. **Download the repository:** Open the [HONESTLY repository](https://github.com/chrisdev5341/Honestly) and select **Code → Download ZIP**.
2. **Extract the ZIP:** Open your Downloads folder and extract the downloaded file.
3. **Open the folder:** Open a terminal in the extracted HONESTLY repository folder.
4. **Check the Skill:** Make sure \`.agents/skills/honestly/SKILL.md\` exists in the folder.
5. **Start Antigravity CLI:** Open or restart the Antigravity command-line interface.
6. **Use HONESTLY:** Type \`/honestly\` when starting a task.

If you added HONESTLY while the CLI was already running, type \`/skills reload\` to refresh the Skills list.

To view available customizations, type \`/agy-customizations\`.

Official guide: [Antigravity Skills](https://antigravity.google/docs/skills/).

### Google Antigravity — IDE

**What this does:** Makes HONESTLY available in the Antigravity IDE, where you can use it during normal AI conversations while working on a project.

**Which download do you need?**

Download the **full repository** through **Code → Download ZIP**. You need its \`.agents/skills/honestly/\` folder so the IDE can find the Skill.

The full repository contains the Skill and additional project material such as research and documentation. You only need the complete \`honestly\` folder for the installation.

1. **Download the repository:** Open the [HONESTLY repository](https://github.com/chrisdev5341/Honestly) and select **Code → Download ZIP**.
2. **Extract the ZIP:** Open your Downloads folder and extract the file.
3. **Open the IDE:** Start Antigravity IDE and open the extracted HONESTLY repository folder as your workspace.
4. **Check the Skill:** Make sure \`.agents/skills/honestly/SKILL.md\` exists in the folder.
5. **Open the agent panel:** Select the agent side panel and open **Customizations**.
6. **Find HONESTLY:** Check whether HONESTLY appears in the list.
7. **Start using it:** Open a new conversation and invoke \`/honestly\`, if available.

For a global installation, place the complete \`honestly\` folder in \`~/.gemini/config/skills/honestly/\`.

Official guide: [Antigravity Skills](https://antigravity.google/docs/skills/).

---

### Codex — desktop app, CLI or IDE

**What this does:** Makes HONESTLY available as a local Skill in Codex. You can ask Codex to use it when coding, reviewing plans, or working on other projects.

**Which download do you need?**

Download the **full repository** through **Code → Download ZIP**. Codex needs the \`.agents/skills/honestly/\` folder that is already included in the repository.

The repository also contains research, documentation, and tests. Those are additional project materials; you do not need to work with them to use the Skill.

1. **Download the repository:** Open the [HONESTLY repository](https://github.com/chrisdev5341/Honestly) and select **Code → Download ZIP**.
2. **Extract the ZIP:** Open your Downloads folder. On Windows, right-click the ZIP file and select **Extract All**. On Mac, double-click it.
3. **Open Codex:** Start Codex and select **Open project**.
4. **Choose the folder:** Select the extracted HONESTLY repository folder. Make sure you choose the main folder containing \`.agents\`, not the smaller \`honestly\` folder inside it.
5. **Check the installation:** Open Codex and type \`/skills\` to see whether HONESTLY appears.
6. **Use HONESTLY:** Start a task with \`$honestly\`.

Example:

\`\`\`text
$honestly Review this plan for unsupported assumptions, risks, and missing steps.
\`\`\`

**Want to use HONESTLY in all your local projects?** Copy \`.agents/skills/honestly/\` into your personal \`~/.agents/skills/honestly/\` folder.

**Can't find HONESTLY?** Check that you opened the correct repository folder, restart or reload Codex, and type \`/skills\` again.

Official guide: [Agent Skills in Codex](https://developers.openai.com/codex/skills).

### Codex Cloud

**What this does:** Makes HONESTLY available in Codex tasks that run online using a GitHub repository.

Unlike the desktop version, Codex Cloud cannot automatically use files stored only on your computer. The Skill must be available in the GitHub repository.

**Which download do you need?**

The GitHub repository used by Codex Cloud must contain the actual Skill folder at \`.agents/skills/honestly/\`.

You can get that folder by downloading the **full repository** or by adding the complete Skill folder from the Skill package to your own repository.

The full repository also includes documentation, research, and other project files. Codex Cloud only needs the Skill folder to discover and use HONESTLY.

1. **Open GitHub:** Go to the GitHub repository that you use for your Codex Cloud tasks.
2. **Check the Skill:** Look for \`.agents/skills/honestly/SKILL.md\` in the repository.
3. **Add it if missing:** Upload the complete HONESTLY Skill folder to the repository and save your changes. You can do this through GitHub or your normal Git workflow.
4. **Select the repository:** Open Codex Cloud and start a task using the repository that contains HONESTLY.
5. **Request the Skill:** Ask Codex to use HONESTLY for the task.
6. **Check the result:** Make sure Codex confirms that it found and used the Skill.

Your GitHub repository must be accessible to your account. Cloud availability depends on your Codex plan and workspace settings.

Official guide: [Codex Skills](https://developers.openai.com/codex/skills).

---

### Other Agent Skills-compatible tools

**What this does:** Lets you install HONESTLY in other AI applications that support the open Agent Skills format. You can also use its guidance in a regular chatbot that does not support Skills.

**Which download do you need?**

There are two options:

- Use \`honestly.zip\` if your application lets you upload a Skill package directly.
- Use **Code → Download ZIP** if your application needs you to copy a Skill folder into a specific location.

The full repository contains the Skill plus the rest of the HONESTLY project. The smaller Skill package contains the files needed to use HONESTLY without downloading all the additional project material.

1. **Download HONESTLY:** Open the [HONESTLY repository](https://github.com/chrisdev5341/Honestly) and select **Code → Download ZIP**.
2. **Extract the ZIP:** Open your Downloads folder and extract the downloaded file.
3. **Find the Skill:** Open \`.agents\` → \`skills\` → \`honestly\`.
4. **Check your AI application:** Open its official documentation and look for instructions about installing Agent Skills.
5. **Copy HONESTLY:** Copy the complete \`honestly\` folder and paste it into the Skill folder required by your application.
6. **Restart the application:** Close and reopen it, or refresh its Skills list.
7. **Test it:** Start a conversation and ask the AI to use HONESTLY for a task.

**Does your chatbot not support Agent Skills?**

You can still use HONESTLY without installing anything:

- Add its guidance to the chatbot's **Custom Instructions** or equivalent settings.
- Upload its context files if the chatbot supports file uploads.
- Paste the relevant guidance directly into a conversation.

If HONESTLY does not appear in your application's Skills list, check the official documentation instead of guessing where the folder belongs.

For further help, open an [installation help request](https://github.com/chrisdev5341/Honestly/issues/new?template=installation_help.yml).

---

## What HONESTLY is designed to improve

| **Principle** | **Intended behavior** |
| --- | --- |
| Truthfulness and uncertainty | Distinguish evidence, assumptions, inferences, and unknowns. |
| Accountability and correction | Recognize material errors and correct them without defensiveness. |
| Context awareness and continuity | Use relevant context that is actually available; never pretend to remember unavailable information. |
| Independent critical thinking | Examine assumptions and alternatives rather than agreeing automatically. |
| Original and useful creativity | Develop distinctive ideas that remain relevant and feasible. |
| Genuine communication | Communicate clearly, naturally, and proportionately. |
| Proactive intelligence and augmentation | Identify meaningful gaps and improvements without generating noise. |
| Tool selection and execution | Use tools when they materially help, and respect permissions and limitations. |

These are design goals, not claims of achieved performance.

## What is in this repository?

| **Location** | **What it contains** | **Included in the Skill download?** |
| --- | --- | --- |
| \`.agents/skills/honestly/\` | The actual Skill: instructions, references, and examples | Yes |
| \`.agents/skills/honestly/SKILL.md\` | Main instructions the agent reads first | Yes |
| \`.agents/skills/honestly/references/\` | Detailed guidance loaded when relevant | Yes |
| \`.agents/skills/honestly/examples/\` | Short examples showing intended behavior | Yes |
| \`docs/research/\` | Research dossiers and evidence behind design choices | No |
| \`docs/evaluations/\` | Test scenarios, rubrics, and evaluation guidance | No |
| \`docs/decisions/\` | Records explaining project and architecture decisions | No |
| \`.github/\` | Automated checks, issue forms, and repository settings files | No |
| \`scripts/\` | Maintainer script that validates and packages the Skill | No |
| \`tests/\` | Automated tests for the packaging script | No |
| \`README.md\`, \`ARCHITECTURE.md\`, \`CONTRIBUTING.md\`, \`SECURITY.md\` | Project, contributor, and security documentation | No |
| \`LICENSE\` | Standard Apache License 2.0 terms for original project material within the scope described in NOTICE | Included in the Skill ZIP |
| \`NOTICE\` | Identifies the original HONESTLY Skill as project-maintainer work and distinguishes it from third-party research sources | Included in the Skill ZIP |

**Repository vs. Skill download:** The repository contains the complete project, including documentation, research, tests, and project history. The downloadable Skill ZIP is deliberately smaller: it contains the runtime Skill files, the Apache-2.0 license text, and the NOTICE file explaining copyright scope and third-party material. Research dossiers and evaluation answer material are kept out of the runtime Skill so they do not consume the assistant's working context or influence evaluation tests.

The same core HONESTLY guidance can also be used without installing the Skill. The ChatGPT Project and Custom Instructions methods described above are examples of how to apply the framework in a regular chatbot.

## Project status

**Publicly published pre-alpha project:** the source repository became publicly available on 23 December 2026. No tagged GitHub Release has been created yet. Installation routes are documented. A basic installation and invocation smoke test passed in the Claude web app; other host surfaces remain untested. No behavioral improvement is claimed.

**Current downloads:** A tagged pre-release can be downloaded from [GitHub Releases](https://github.com/chrisdev5341/Honestly/releases) once published. Until then, use the [latest successful package build](https://github.com/chrisdev5341/Honestly/actions/workflows/skill-package.yml) in GitHub Actions. GitHub Actions artifacts are temporary and expire automatically. The [Publish HONESTLY pre-release workflow](https://github.com/chrisdev5341/Honestly/actions/workflows/publish-release.yml) creates the first tagged release after the rights and public-profile reviews have been confirmed.

Platform compatibility and evaluation information is documented in [Platform compatibility](docs/COMPATIBILITY.md) and the [release checklist](docs/RELEASE_CHECKLIST.md). No benchmark improvement is claimed.

## Documentation

- [Installation guide](docs/INSTALLATION.md) — detailed platform-specific installation and troubleshooting.
- [Repository guide](docs/REPOSITORY_GUIDE.md) — what each file and folder does, why it exists, what is visible, and what is included in the Skill download.
- [Project charter](docs/PROJECT_CHARTER.md) — mission, principles, scope, and development stages.
- [Architecture](ARCHITECTURE.md) — system boundaries, package structure, evaluation approach, and quality gates.
- [Research overview](docs/research/README.md) — how the research is organized and how to interpret it.
- [Research rights and reuse](docs/research/RIGHTS_AND_REUSE.md) — how third-party sources and project-authored summaries are treated.
- [Research rights and reuse](docs/research/RIGHTS_AND_REUSE.md) — how third-party papers, software references, and summaries are treated.
- [Research quality review](docs/research/research-quality-review.md) — methodology, APA 7 status, and remaining source checks.
- [Behavioral design review](docs/research/behavioral-design-review.md) — evidence-informed synthesis and design rationale.
- [Research dossiers](docs/research/skill-dossiers/README.md) — focused evidence reviews for each principle and tool selection.
- [Platform compatibility](docs/COMPATIBILITY.md) — documented install paths versus tests still pending.
- [Evaluation guide v0.3](docs/evaluations/chatgpt-project-manual-test-v0.3.md) — 25 manual scenarios.
- [Evaluation results and revision process](docs/evaluations/RESULTS_AND_REVISION_PROCESS.md).
- [Contribution guide](CONTRIBUTING.md), [Code of Conduct](CODE_OF_CONDUCT.md), and [Security Policy](SECURITY.md).

## License

The project maintainer identifies the original HONESTLY Skill text as their own original work and retains copyright in that material. The maintainer makes that original Skill material available under the [Apache License 2.0](LICENSE); the licence grants use rights but does not transfer ownership. The [NOTICE](NOTICE) explains the scope of the project licence and makes clear that the research papers, studies, datasets, and other third-party sources discussed in the research documents remain the property of their respective authors and rights holders. HONESTLY uses those sources as references for its design; it does not claim to own the underlying research or grant rights to reuse third-party material.

---

HONESTLY is not about making AI sound smarter. It is about making AI assistance more useful, trustworthy, and accountable—and being transparent about the evidence.
