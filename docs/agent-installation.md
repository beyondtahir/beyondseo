# Install BeyondSEO in your assistant

**For normal chat or Work mode**, [download the Work skill ZIP](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.zip) in your browser. Choose your app’s skill upload option and select the ZIP. Open a fresh chat and select **beyondseo-work**. The assistant uses its own page reader or the evidence you provide. There is no separate browser, Python or terminal setup.

**If there is no installer**, [download the single Markdown file](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.md). Attach it or paste its contents into the conversation and ask, “Follow BeyondSEO and review this page.” Include a URL or paste the page. This works for that chat only.

**Quick check** — In a fresh chat, select the saved skill or plugin. Ask “What version of BeyondSEO are you using? Suggest a title for this sample text using only its facts. We bake sourdough in Leeds.” Check the version and that the title uses the supplied facts. To confirm persistent installation, also check the app's own list. A plausible answer alone cannot establish installation.

| Your app | Start here |
|---|---|
| ChatGPT | [Skills, plugins or a single attachment](#chatgpt-work) |
| MiniMax | [Import from GitHub or use a file](#minimax) |
| Any app with a plugin importer | [Install a plugin](#install-a-plugin) |
| Claude website / desktop / Cowork | [Upload the skill bundle](#claude-website-and-desktop-skills) |
| Claude Code | [One local installation command](#claude-code) |
| Codex | [One local installation command](#codex) |
| Hermes Agent | [Choose your active profile](#hermes-agent) |
| OpenClaw | [Choose your agent's workspace](#openclaw) |
| Cursor | [Install in your coding project](#cursor) |
| Lovable | [Import a workspace skill](#lovable) |
| Vercel / v0 project | [Install in the agent managing the project](#vercel-and-v0-projects) |
| Another assistant | [Check its capabilities](#other-assistants) |

## Install a plugin

Use [beyondseo-plugin.zip](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-plugin.zip) if the app explicitly accepts **plugin ZIPs**. If the app accepts an extracted plugin directory, choose the folder containing `plugin.json`. If it takes a GitHub plugin subdirectory, use `plugins/beyondseo` inside `https://github.com/beyondtahir/beyondseo`. Select **BeyondSEO** in a new task.

The Work ZIP includes all playbooks, guides, templates and the backlink catalog, with no Python required. The full plugin ZIP includes the native crawler and report generator as well. Pick one. No code runs automatically on import. The compact GitHub marketplace entry offers the chat instructions and backlink table without the full download. These GitHub downloads do not create a public directory listing. Installing a plugin on a desktop does not automatically save it to every cloud workspace.

### If an assistant offers installation tools

Paste this request in the target assistant:

```text
Install BeyondSEO from https://github.com/beyondtahir/beyondseo in this app.
Use the Work ZIP for a skill uploader or the full plugin ZIP for a
plugin importer. Keep all playbooks and reference files. Check that it
is enabled in this app. Keep existing installations. If saving is unavailable,
use the Work instructions you can read in this chat or give me the
one-file download link.
Do not start a crawl or change my computer.
```

Use a supported importer. When the ZIP importer is unavailable and a compact install is acceptable, choose `plugins/beyondseo/skills/beyondseo-work`. For desktop and cloud tools, confirm which machine the tools actually operate on. A refusal to write a personal skills folder only affects that route. Do not send users to a global directory, ask for full disk access or remove shared links for a chat installation.

## ChatGPT Work

1. If [Skills](https://chatgpt.com/skills) offers **Add skill → Upload from your computer**, select [beyondseo-work.zip](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.zip). Use `@beyondseo-work` in a fresh chat. Labels depend on workspace settings.
2. If you use **Plugins**, select an existing BeyondSEO entry in your workspace if available. For workspaces with [Plugin Creator](https://learn.chatgpt.com/docs/build-plugins), attach [beyondseo-plugin.zip](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-plugin.zip) to Plugin Creator and ask it to create a private skills-only plugin from the package. Check the created plugin and select **Install** if prompted. A normal attachment alone does not install it.
3. If neither control is available, use the [one-file chat option](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.md). No Mac reinstall is needed.

For a team, a workspace admin can [import the GitHub marketplace](https://learn.chatgpt.com/docs/enterprise/plugin-management) from `https://github.com/beyondtahir/beyondseo` with the path left empty. Check the import result and make BeyondSEO available to the intended users. They can then select it in Plugins. Workspace availability and public listing are separate.

### Optional full skill in Work

For native crawling and generated reports, use the [full skill ZIP](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-skill.zip) in the skill uploader. It contains `beyondseo/SKILL.md` and Python source. When updating this full skill, use **Replace existing** if offered. Start a fresh task and check the version, playbook and `scripts/run.py` access. Only prepare the [native runtime](#crawler-setup-in-a-hosted-environment) when execution is supported. A chat with only skill list/read controls cannot persist an installation itself. Keep using the working skill if one is already registered.

## MiniMax

In **Plugins · Skills**, import [beyondseo-work.zip](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.zip) with the skill uploader if available. For a compact installation in a GitHub skill importer that accepts a folder, use [the Work skill folder](https://github.com/beyondtahir/beyondseo/tree/main/plugins/beyondseo/skills/beyondseo-work). If the picker only accepts a repository, enter `https://github.com/beyondtahir/beyondseo` and look for **beyondseo-work**. Some importers find only the native `beyondseo` skill at the root. For plugin import, choose the [plugin package](#install-a-plugin). Open a fresh task and verify the enabled entry. [Work and Coding modes](https://code.minimax.io/docs/code/workflows/modes) use the same underlying agent capabilities.

If only marketplace browsing is offered, use the [one-file chat option](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.md). The [MiniMax marketplace](https://code.minimax.io/docs/code/agents/plugins) has its own review process. For MiniMax Code CLI, extract the plugin ZIP inside `<data-dir>/plugins/beyondseo/` with `plugin.json` directly inside that folder. The [default data directory](https://code.minimax.io/docs/cli/configuration) is `~/.minimax`. Verify with `mcode plugin list -m local`. Leave any existing installation intact until you have checked its location and version.

## Full skill troubleshooting

### When Work cannot save or run it

If you only need an ordinary chat workflow, use the [Work download or single file](#install-beyondseo-in-your-assistant). The following runtime checks apply to the full package.

| Error | What the assistant should do |
|---|---|
| HTTP 422 during save | Keep the exact response, operation, BeyondSEO version and archive checksum. Record any flagged file or request ID shown by the host, with credentials removed. If chat’s save tool failed, try the native archive importer once. If the reason is still unavailable, report the rejection to workspace support. |
| Chat has skill list/read tools but no save tool | Use the native archive importer above, including **Replace existing** for an update. Missing chat tools do not prove the UI cannot save the skill. |
| An explicit safety-scan rejection | Read the flagged file/rule, explain the finding and correct the actual issue. Use workspace support if the reason is unavailable. Keep scanning and approval controls enabled. |
| Permission denied launching Python | Identify which path was denied. Use an execution folder supported by that Work environment with `--venv`; do not place a virtualenv inside a read-only or non-executable skill mount. |
| Skill is listed, but its preview will not load | Open a fresh Work task and check whether it can read `SKILL.md` and a supporting file. If it still cannot load them, report the exact preview or task error. Reinstalling Python cannot repair the host’s file preview. |
| Saved skill, missing bundled files | Re-import the complete bundle through the supported workflow and verify a playbook, the catalog and `src/beyondseo/cli.py` are accessible. |
| Browser cannot launch | Inspect `doctor`; install Chromium/system libraries only where the host permits them. HTTP mode can read initial HTML, but does not establish JavaScript coverage. |
| Chromium download times out | Retain the official download error. Check for an already available permitted host browser; otherwise continue HTTP/supplied-evidence work. Do not disable TLS or repeatedly download without a bound. |
| DNS fails while fetching robots | Report the name-resolution failure and the withheld page request separately. It is not a robots disallow or proof the website is offline. Use a permitted host fetch or supplied capture if available. |
| GitHub download says `Could not resolve host` or `NameResolutionError` | Download the named skill ZIP from [the latest release](https://github.com/beyondtahir/beyondseo/releases/latest) on a device that can reach GitHub, then use the Work skill importer above. If that device cannot reach GitHub either, contact the network administrator or retry after DNS is restored. Uploading does not repair the workspace's DNS, dependency downloads or live crawling; check each separately. |
| Website requests work through a proxy in other tools, but BeyondSEO reports DNS failure | Check local target DNS separately from the proxy: BeyondSEO requires local destination resolution and pins a validated IP even when using an HTTP proxy. A proxy that only resolves names remotely does not meet that requirement. Use a permitted host browser/fetch or supplied captures, or ask the workspace administrator for an approved resolver. Never disable address checks or publish proxy credentials. |

The package validator does not call Work's save service or safety scanner. There is no BeyondSEO switch that grants workspace permissions or guarantees acceptance. Keep a failed save separate from a failed runtime setup; correcting one does not prove the other is resolved.

### Keep an audit going in Work

After a failed native DNS or connection check, continue with an available browser rather than reinstalling Chromium. Ask Work:

```text
Use BeyondSEO to audit my website. If its crawler cannot reach the pages,
use the browser already available in this Work task. Open the public pages
directly and continue with the evidence you can read.
```

- **Work with Chrome already connected:** use the offered Chrome integration for the public site. If Work prompts for access, review that prompt. The integration can read and interact with open tabs. BeyondSEO only needs the tab for the agreed website. [Using your regular browser in ChatGPT](https://learn.chatgpt.com/docs/chrome-extension).
- **Work in the desktop app:** if Chrome access is unavailable or unnecessary, try the app’s built-in browser. Reference `@Browser` where the app supports it. [Built-in browser controls](https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app).
- **Work on the web:** use a browser tool offered in the task, such as the cloud browser if enabled. If there’s no browser, use a permitted tool that can open the exact public URL or work from supplied files. The cloud browser has its own tabs and account state. [Work cloud browser availability](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt).

The assistant handles [capturing and importing the pages](browser-search.md#continue-a-website-audit-from-saved-pages). If its tool returns only page text, BeyondSEO can import the verbatim excerpt for a content review. Headers, markup, indexing and site coverage stay unmeasured. A search snippet or a blocked page does not count as an inspected page.

## Claude website and desktop Skills

For chat and Cowork, first try [beyondseo-work.zip](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.zip) with the Skills uploader. Check for `beyondseo-work` in a new chat. Choose the full workflow below if you need the Python crawler.

Check the actual account capabilities separately. Saving a skill and running it in Claude Chat does not establish Cowork access; if Cowork displays an upgrade requirement, report that feature as unavailable on that account. BeyondSEO does not change the subscription or require an upgrade merely to use another available execution route.

1. Download the [official skill ZIP](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-skill.zip). Upload the named skill bundle. GitHub’s automatic source ZIP is meant for extraction.
2. Check **Settings → Capabilities**. The required file capability may be called **Create and edit files** or **Code execution and file creation**. Use the settings your account or workspace permits.
3. In the current layout, open **Plugins → Your plugins → Show all → Add → Upload plugin** and select the skill ZIP. Despite the button label, the upload screen accepts a ZIP containing `SKILL.md`. If you still have the previous layout, use **Customize → Skills → + → Create skill → Upload a skill**. [Claude’s layout changes](https://support.claude.com/en/articles/17740565-manage-plugins-skills-and-connectors-from-one-plugins-page).
4. Find BeyondSEO in **Your plugins** (filter by **Skills**) or in the earlier Skills list. Enable it if prompted. Start a new chat or Cowork session and ask: “Use BeyondSEO. Read its backlink catalog and run the basic crawler check. Tell me which steps succeeded.”

The archive contains one `beyondseo/` folder, matching `name: beyondseo`, with `SKILL.md` and every runtime resource. Its description is under Claude.ai's documented 200-character limit. The builder also checks a maximum of 200 archive files, including its receipt: Claude Desktop rejected a larger bundle at save time. Reporting and industry guidance is indexed in two consolidated files to stay within this limit without removing capabilities. Creating an account or entering hosting credentials is unnecessary for installation. Organization permissions can affect whether uploads are available. [Create a custom skill](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

If the upload says **“Zip contains too many files (maximum 200)”**, use a bundle built from version 2.7.1 or later. Do not upload the GitHub source archive, remove arbitrary runtime files, or disable the scan. This observed package-limit error does not establish the cause of a different host's unexplained HTTP 422.

Already installed? Open **More actions → Upload new version**. If Claude asks for a `.skill` file, make a copy of the downloaded ZIP named `beyondseo.skill`. Keep the archive contents as downloaded.

Saving the skill does not install Python packages. Ask Claude to follow [crawler setup](#crawler-setup-in-a-hosted-environment) using its available execution environment. The Claude API and Claude Code have separate runtime and installation rules.

### Prepare the upload from source

Download and extract the [complete source](https://github.com/beyondtahir/beyondseo/archive/refs/heads/main.zip). Open a terminal in the extracted `beyondseo-main` folder containing `SKILL.md` and `scripts`. Run:

```sh
python3 scripts/build_skill.py --out ../beyondseo-skill.zip
```

On Windows, use `py -3` instead of `python3`. The builder needs Python 3.10+ but no crawler dependencies, Git or API key. Upload the resulting `beyondseo-skill.zip` using steps 2–4 above. An assistant with file and shell tools can perform this preparation for you. Keep the ZIP and its checksum outside the source folder.

The normal setup also installs the free report renderer. After setup, use `present` for [branded PDF/HTML reports](branded-reports.md). PDF export itself needs no browser or search access; HTML remains available if PDF rendering is unavailable.

## Local assistants: get the folder once

**Without Git:** download the [complete source ZIP](https://github.com/beyondtahir/beyondseo/archive/refs/heads/main.zip), extract it, and open a terminal in `beyondseo-main`. A named skill ZIP, when offered, extracts as `beyondseo` instead. This works when Windows says Git is missing. Confirm that you can see `SKILL.md` and `scripts` directly inside that folder.

**With Git:**

```sh
git clone https://github.com/beyondtahir/beyondseo.git
cd beyondseo
```

Run just the command for your assistant below. It copies the complete skill and prepares the crawler. Python **3.10+** is required; **3.12** is recommended. On Windows PowerShell replace `python3` with `py -3`. Activation and execution-policy changes are unnecessary.

After setup, the launcher hands off to the installed runtime before checking the engine's Python requirement. This allows an older default `python3` to start an already prepared compatible runtime; it does not make the engine compatible with old Python. If no compatible runtime exists, run setup with Python 3.10+.

## Claude Code

In Claude Code 2.1.275 or later, install the compact Work plugin with `/plugin install beyondseo --marketplace beyondtahir/beyondseo`. On older versions, use `/plugin marketplace add beyondtahir/beyondseo` and then `/plugin install beyondseo@beyondtahir`. Reopen the session and check the enabled plugin. For the full native skill use the alternative below.

```sh
python3 scripts/install_skill.py --host claude-code --setup
```

This starts with the HTTP crawler. For native JavaScript rendering, add `--with-browser` or run `browser-setup` later. The personal location is `~/.claude/skills/beyondseo`. For a project install, add `--workspace "/path/to/project"`. If both locations have BeyondSEO, Claude Code can give the personal copy precedence. Check which `SKILL.md` it loads before troubleshooting. Start a new Claude Code session, then use:

```text
/beyondseo Audit https://example.com and give me a practical improvement plan.
```

[Claude Code skills](https://code.claude.com/docs/en/skills).

## Codex

For the compact Work plugin in Codex CLI, use `codex plugin marketplace add beyondtahir/beyondseo` and `codex plugin add beyondseo@beyondtahir`. Verify with `codex plugin list`. For the full native skill use the alternative below.

```sh
python3 scripts/install_skill.py --host codex --setup
```

The personal location is `~/.agents/skills/beyondseo`. Add `--workspace "/path/to/project"` for project scope. Select BeyondSEO in the skill list; CLI and IDE users can invoke `$beyondseo`. If it is not listed, refresh or open a new session. [Official skill guidance](https://learn.chatgpt.com/docs/build-skills).

## Hermes Agent

```sh
python3 scripts/install_skill.py --host hermes --setup
```

The helper uses `HERMES_HOME` when set. Otherwise it uses `~/.hermes` on macOS/Linux or `%LOCALAPPDATA%/hermes` on native Windows. If a named profile is active but its path is unavailable, the helper asks for that exact location instead of silently installing into the default profile:

```sh
python3 scripts/install_skill.py --host hermes --profile-home "/path/to/active-profile" --setup
```

Start a new Hermes session and ask it to list skills, then invoke `/beyondseo`. Check its active profile if the skill is missing. Remote or container terminals need the same source files and a runtime prepared there.

Hermes' URL importer may fetch only directly referenced resources on some versions. Use the complete folder workflow here so the Python package and nested catalog are retained. Hermes has its own skill scanner; review actual findings and keep its policy enabled. [Hermes skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/) · [Native Windows guidance](https://hermes-agent.nousresearch.com/docs/user-guide/windows-native).

## OpenClaw

For one agent, use its actual workspace:

```sh
python3 scripts/install_skill.py --host openclaw --workspace "/path/to/agent-workspace" --setup
```

For a shared installation under the current state directory:

```sh
python3 scripts/install_skill.py --host openclaw --setup
```

Shared installation uses `OPENCLAW_STATE_DIR/skills/beyondseo`, or `~/.openclaw/skills/beyondseo` with the default state. Confirm discovery with `openclaw skills list` and `openclaw skills check`, then ask that agent to use BeyondSEO.

A sandboxed agent needs Python and optional Chromium **inside its execution environment**, even if they work on the Gateway host. Ask the administrator to provide those capabilities through the supported sandbox setup. BeyondSEO is distributed through this repository; these instructions do not assume a ClawHub listing. [OpenClaw skills](https://docs.openclaw.ai/tools/skills) · [Skill configuration](https://docs.openclaw.ai/tools/skills-config).

## Crawler setup in a hosted environment

The assistant should identify an approved writable/executable runtime directory. The paths below are placeholders that it must replace with actual paths from its environment:

```sh
python3 "/path/to/beyondseo/scripts/setup.py" --venv "/approved/runtime/beyondseo"
python3 "/path/to/beyondseo/scripts/run.py" --runtime "/approved/runtime/beyondseo" doctor --no-browser
```

External setup builds from a temporary source copy in the selected runtime directory. It does not write build files into the original skill mount. Use the same `--runtime` when crawling. If the environment cannot execute Python or download dependencies, that remains a host capability limitation; moving files arbitrarily or changing security controls is not a supported fix.

For a normal writable local skill folder, `python3 scripts/setup.py` uses its own `.venv`. The normal setup skips Chromium. With the local installer use `--setup`. [Detailed runtime troubleshooting](setup.md).

## Know when installation is complete

For the compact plugin or Work skill use the [quick check](#install-beyondseo-in-your-assistant). It has no native runtime to diagnose.

For the full plugin ZIP or native skill, ask your assistant:

```text
Check my BeyondSEO installation. Can you find the skill in this host's
Skills list, read its bundled backlink catalog, and run its native doctor?
Report each result separately. Do not contact a website.
```

Check registration, access to bundled files, HTTP readiness, browser readiness and public page access separately. Use `doctor --no-browser` for HTTP-only setup. A skipped browser shows as untested. Only check access to a real site when the user requests it.

## Updates and existing installations

Running the same local install again is safe: an identical installation is reported as already installed. After obtaining a newer source folder, add `--update` to the original command. The helper verifies the previous receipt, preserves the old folder under `beyondseo-backups` outside the host's skill discovery folder, and installs a fresh copy. An existing local `.venv` directory is copied back to its original absolute path so an update does not remove a working runtime; the backup remains intact. External or symlinked runtime directories are not copied. Changed skill files are preserved and require review before replacement. Add `--setup` to install or refresh dependencies, then run doctor; preserving a runtime is not proof that it satisfies new dependencies.

Use `--dry-run` to preview without writing or downloading anything. Use `--dest "/exact/path/beyondseo"` for a custom skill location. This is a filesystem installer; it does not save a ChatGPT workspace skill or change host settings. For web uploads, use the host's supported update controls and avoid leaving two enabled versions.

## Other assistants

Start with the [Work skill](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.zip). If the app expects a folder, extract it and select the directory containing `SKILL.md`. For a Markdown-only app, attach or paste the [one-file version](https://github.com/beyondtahir/beyondseo/releases/latest/download/beyondseo-work.md). Installing permanently requires a save or import feature in that assistant.

A host that reads the Agent Skills format can load the workflow. Full native crawling additionally requires accessible source files, Python 3.10+, permitted network access and, for rendered pages, Chromium execution. Register the complete folder using that host's documented controls, then run the checks above. Compatibility with the format is not a promise of every agent's save permissions, tools or operating environment.

## Package review and support

Read [what the package does and accesses](permissions.md). `python3 scripts/validate_skill.py` checks the description, required resources and bundled links without network access. It does not certify a host's safety decision.

For an installation issue, include the app name, version, operating system or cloud environment, whether saving or execution failed, and the exact redacted error. Do not include passwords, keys or private client reports. [Report an installation issue](https://github.com/beyondtahir/beyondseo/issues/new?template=installation.yml).

## Search and browser readiness after installation

Run `beyondseo doctor` in the actual task runtime. Reuse an available host browser when appropriate; `beyondseo browser-setup` checks first and installs missing free local Chromium components only when requested. See [browser-assisted Google search](browser-search.md) and [diagnostics by environment](discovery-diagnostics.md). Installing a skill does not itself grant browser control or network permission.

## Check model access separately

Before blaming BeyondSEO for an agent that cannot start, try one short model response without tools. A saved sign-in indicator does not prove the next request will succeed. For example, if Claude Code's actual response says its OAuth token expired, run `claude auth login` and complete sign-in; reinstalling BeyondSEO or Chromium does not repair that login. Keep authentication failures separate from website or search-provider failures.

Hermes can use an already configured subscription or local model. OpenClaw can use a supported subscription login or local Ollama model. These are host choices, not dependencies required by BeyondSEO. Test that the chosen model can call tools and read evidence; a successful text-only reply does not establish a completed audit. Do not copy credential files between agents. Use each host's supported sign-in flow when needed.

When installing OpenClaw itself, check the selected release's Node requirement before installation. BeyondSEO's Python requirement is separate. Follow [OpenClaw installation](https://docs.openclaw.ai/install) and [local Ollama setup](https://docs.openclaw.ai/providers/ollama/setup); retain existing host configuration unless a particular change is needed and authorized.


## Cursor

Cursor supports the standard skill folder and its bundled scripts. From the downloaded BeyondSEO folder, install into the project you actually edit:

```sh
python3 scripts/install_skill.py --host cursor --workspace "/path/to/website-project" --setup
```

1. Open that website project in Cursor. On Windows use `py -3` instead of `python3`.
2. Refresh skills/start a new session and select `/beyondseo` in Agent chat. Confirm it appears under the app's Skills controls.
3. Ask: “Use BeyondSEO to inspect this website. Apply the agreed on-site improvements while preserving its design. Do not deploy until I authorise it.”
4. Run the installed `scripts/run.py doctor` in the actual terminal. Registration, native HTTP and browser readiness are separate checks.
5. For personal installation omit `--workspace`. For a cloud agent, include the project skill in its authorised repository/environment and prepare its runtime there. Unsynced personal skills are not automatically available remotely.

The command is implemented locally. It does not install Cursor itself or grant permissions. A URL-based prompt can ask Cursor to perform these same steps:

```text
Install BeyondSEO from https://github.com/beyondtahir/beyondseo for this
Cursor project using scripts/install_skill.py --host cursor --workspace
with this project's actual path and --setup. Read docs/agent-installation.md.
Confirm skill discovery and doctor results. Do not modify my website yet.
```

The installer uses `.cursor/skills/beyondseo` for a project and `~/.cursor/skills/beyondseo` for personal installation. Cursor also discovers `.agents/skills/beyondseo`, which Vercel's Skills CLI uses. Choose one installation method for a project to avoid duplicate copies.

Cursor's **From GitHub Repository** control currently expects a plugin marketplace with `.cursor-plugin/marketplace.json`; it is not a standalone `SKILL.md` importer. For BeyondSEO, use the command or chat prompt above, or the [Skills CLI route](#vercel-and-v0-projects). No existing rules, MCP settings or cloud-sync preferences need to change.

[Official Cursor skills](https://cursor.com/docs/skills) · [Cursor automations](https://cursor.com/docs/cloud-agent/automations).

## Lovable

After import, follow [the dedicated Lovable execution guide](lovable.md). It covers mounted skill execution, private runtime recovery, capture limits and optional monitoring without changing application settings.

Lovable now documents native workspace skills and GitHub imports. A workspace owner/admin can:

1. Open **Settings → Skills → Add → Import from GitHub**.
2. Paste `https://github.com/beyondtahir/beyondseo`. For a version not yet published, use the local package/manual route; the public URL cannot fetch unpublished local changes.
3. For a ZIP, choose **Settings → Skills → Add → Upload ZIP**, browse to the prepared bundle, then choose **Import archive**. Expand **Beyondseo** and inspect **Bundled files**: check `docs/website-work.md`, `src/beyondseo/projects.py`, `scripts/run.py`, the logo and backlink catalog. Use the prepared skill bundle, not an arbitrary repository ZIP with tests and private outputs.
4. Open the website's project chat, type `/beyondseo`, and select **Beyondseo — Workspace skills**. Confirm the skill chip is attached before sending. Ask it to follow `docs/website-work.md` and inspect the current source and preview before editing.
5. Check the actual tools. Importing Python files does not establish that Python, browser downloads or persistent background workers can run. Use the project's native tools when available and report any missing crawler coverage separately.

You can also ask Lovable's chat:

```text
Import BeyondSEO from https://github.com/beyondtahir/beyondseo as a workspace
skill using your supported Skills import. Preserve existing skills and project
knowledge. Confirm registration and bundled resources. Then use it on this
project when I request SEO work. Do not publish or create a dashboard yet.
```

If chat cannot import, use the Settings steps above; reading the URL alone is not installation. Current documented limits: 200 files, 1 MB per file and 10 MB total content. BeyondSEO's validator enforces these limits. The local installer cannot register a Lovable workspace skill. An owner/admin may use the native importer independently of a connector. A connector error mentioning `workspaces:write` or `projects:write` concerns that connector grant; it does not prove the archive is invalid. Use the authorised native UI where available, or correct that connector's permissions through its supported setup. Preserve existing skills and project knowledge.

For implementation, Lovable's agent edits the existing application and checks its preview. For recurring work, a connected worker and durable store are separate setup. Ask before provisioning or exposing a monitor. The existing chat operates the project; dashboard AI is optional and not included automatically in editor credits.

[Official Lovable skills/import guide](https://docs.lovable.dev/features/skills) · [GitHub sync](https://docs.lovable.dev/integrations/github).

## Vercel and v0 projects

Vercel hosts the application; install BeyondSEO into the agent that manages its source (Cursor, Codex, Claude Code or another supported host). For example, use the Cursor command above with the Vercel-connected repository. There is no `--host vercel` that registers a skill in the hosting dashboard.

Vercel's open Skills CLI can install a GitHub skill into supported agents. Run this from the website project and choose the intended agent:

```sh
npx skills add https://github.com/beyondtahir/beyondseo
```

For an explicit Cursor project installation:

```sh
npx skills add https://github.com/beyondtahir/beyondseo --agent cursor --skill beyondseo --copy
```

For unpublished local changes, replace the URL with the absolute path to the extracted complete `beyondseo` skill folder. The public URL always reads the published version. Skills CLI 1.7.0 was exercised with a local bundle in an isolated project: all source-file hashes matched and existing rules, settings and a separate skill were retained. This checks installation, not a Cursor Agent session or Vercel deployment. The CLI may maintain its own skill lockfile; review any existing BeyondSEO collision before confirming a replacement. Its optional telemetry can be disabled with `DISABLE_TELEMETRY=1`.

After copying, use the installed folder (the tested CLI used `.agents/skills/beyondseo`):

```sh
python3 .agents/skills/beyondseo/scripts/setup.py
python3 .agents/skills/beyondseo/scripts/run.py doctor
```

Use `py -3` on Windows. Confirm BeyondSEO in the agent's skill picker too. Copying the skill does not install dependencies or a background service. Use BeyondSEO's Python installer if a generic importer omits resources, and keep existing installation receipts/configuration intact.

1. Connect/open the website's source using its existing project workflow.
2. Install BeyondSEO in that coding agent and inspect the site before edits.
3. Make scoped changes and run the existing build and preview checks.
4. Keep previews separate from production. Publish only within the user's authorisation.
5. For scheduled work, prepare a durable worker and a protected trigger. Vercel Cron invokes production HTTP endpoints; it does not keep a browser or Python process running indefinitely. Do not store persistent client state on a Function's temporary filesystem. A preview-only test does not demonstrate cron execution.

In v0, first check the actual available skill and execution controls. If it cannot register/run the complete skill, work through the connected repository in a supported agent; do not report native v0 installation as tested.

[Official Vercel skills](https://vercel.com/docs/agent-resources/skills) · [Skills CLI](https://skills.sh/docs/cli) · [Vercel Cron](https://vercel.com/docs/cron-jobs).

## Website implementation and optional monitor

After installation, [website work](website-work.md) explains design-preserving edits, private project records, optional monitoring, bounded review jobs and off-site planning. These functions use the current agent's chat. Installation alone starts no crawl, schedule, publishing job or dashboard. Runtime/model access and credentials are not inherited across hosts.

### Optional Google connection and specialist agents

Ask **“Check Google access and set up BeyondSEO's specialists for this project.”** The assistant should inspect actual available connectors, browser and delegation first. For a local Codex or Claude Code project, [agent-setup](operations.md#install-specialist-definitions) writes namespaced role definitions without replacing unrelated settings. The actual host must load them and perform permitted delegation. Hermes and OpenClaw use their exposed native delegation tools; other hosts fall back to sequential specialist responsibilities when needed.

For private search/analytics data, follow [Google account access](operations.md#google-account-access). Existing suitable connections and browser exports remain options; native consent needs the optional Google libraries and a configured OAuth client. The base crawler remains independent. A saved skill, installed roles, saved credentials and successful property access are different readiness checks.

The optional [Publishing Agent](backlink-posting-guide.md#write-and-publish-original-articles) writes complete original SEO/AEO articles and uses the host's permitted browser within an approved campaign. It can reuse a signed-in account or guide signup. Five/week is a proposed target subject to platform rules; a real host scheduler is required for recurring publication. Installation never authorises posting or creates that scheduler.


### Preserve existing settings

Add BeyondSEO as its own skill. Do not replace existing rules, workspace/project knowledge, MCP settings, deployment settings or other skills. The local installer writes only the selected `beyondseo` folder and its receipt; it refuses an unmanaged existing folder and refuses to overwrite modified installed files. A requested update backs up the prior managed installation. Lovable imports must add a new skill; inspect any name collision before replacing it.

The optional project monitor works across all these hosts, including ChatGPT Work, Claude, Hermes and OpenClaw. Use a private HTML artifact where local serving is unavailable. See [monitoring in each execution environment](website-work.md#offer-monitoring-once).
