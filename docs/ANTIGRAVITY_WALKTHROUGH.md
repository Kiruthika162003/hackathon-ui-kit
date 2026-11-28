# Google Antigravity in 10 steps

A short, plain-words version of Google's codelab "Getting Started with Google
Antigravity", adapted to this kit. Do the steps in order with this folder
(`hackathon-ui-kit`) as your project. Original, with screenshots:
https://codelabs.developers.google.com/getting-started-google-antigravity

**You need:** a personal Google account, Google Chrome, and Antigravity
installed (Windows: `winget install --id Google.Antigravity -e`).

---

## Step 1. What you are looking at

- **Antigravity 2.0** is the standalone app: a command center where agents work
  inside projects. This is what winget installs.
- **Antigravity IDE** is a separate editor you can add later. The CLI and SDK
  are not part of this walkthrough.

## Step 2. Install and sign in

1. Download from https://antigravity.google/download or use winget.
2. In the installer choose **Continue with Google** and sign in with your
   personal account. "Use business account" is for Google Cloud billing; skip it.
3. Click **Open Antigravity**, pick a theme, skip plugins if you like, accept
   the terms, **Finish**.
4. Optional: the top-right **Install Antigravity IDE** button installs the
   editor (standalone, or as a VS Code / JetBrains / Zed extension).

Check: the app opens and greets you by name.

## Step 3. Projects, conversations, settings

**Project**

1. Left bar, under Projects, click **Create New Project** then **New Project**.
2. **Add Folder** and pick this repo folder. (You can add more folders later in
   Project settings.) Click **Create**.
3. Click **Start first conversation**. In the chat box: model picker at the
   bottom, `+` to attach, `@` to mention a file, `/` for commands.
4. First prompt to try here:

   ```text
   Run `python shared/demo_logic.py` in this project and explain the output in two lines.
   ```

**Conversations**

5. Three dots next to the conversation, **Rename**, call it `conv-intro`.
6. `+` next to the project starts a second conversation. Ask anything, rename it.
7. **Conversation History** (top left) lists them all.

**Project settings** (gear next to the project)

8. Security preset: whether terminal commands and file access wait for your
   review. Keep it on review during the hackathon.
9. Agent behaviour: whether plans need your approval before execution.
10. Allowed paths and URLs, and which MCP tools this project may use.
   Global defaults live under **Settings** (bottom left).

## Step 4. Slash commands

Type `/` in the chat box to see them.

- `/plan` writes an implementation plan first, then executes after you approve.
- `/browser` starts a browser sub-agent in Chrome (Chrome must be your default
  browser; allow the permission prompt).
- `/schedule` creates recurring or one-off tasks (same as Step 5).

Try on this kit:

```text
/plan Add a dropdown called mode with options fast and accurate to all four UIs and pass it to run_model as a keyword argument with a default.
```

## Step 5. Scheduled tasks (Automations)

1. Open **Automations** in the left bar, click **New**.
2. Describe the task and when it runs, then **Add Scheduled Task**.
3. The codelab's examples: a daily 6 PM meeting reminder, and a break reminder
   every 20 minutes. Tasks can be disabled or deleted.

Hackathon version:

```text
Every 2 hours start each of the four apps, call its /health or home page, and tell me which one fails.
```

## Step 6. MCP servers

1. **Settings** then **Customizations**, section **Installed MCP Servers**.
2. **Open MCP Config** opens `~/.gemini/config/mcp_config.json`
   (Windows: `%USERPROFILE%\.gemini\config\mcp_config.json`). It starts empty.
3. **Add MCP** shows ready-made servers, mostly Google Cloud. The codelab adds
   **Google Cloud Run**, which writes:

   ```json
   {
     "mcpServers": {
       "cloudrun": {
         "command": "npx",
         "args": ["-y", "@google-cloud/cloud-run-mcp"]
       }
     }
   }
   ```

4. Each server lists its tools; switch tools or the whole server on and off.
   Other remote MCP servers go in the same file.

Test prompt from the codelab (needs a Google Cloud project, skip if you have
no credits):

```text
Build and deploy a Cloud Run service
```

## Step 7. Artifacts

Artifacts are the things the agent produces beside chat: task lists,
implementation plans (from `/plan`), walkthroughs, code diffs, screenshots.
They are not produced for every request.

1. Paste:

   ```text
   /plan Design a Node application that I can run from the command line to get me the latest news from Google.
   ```

2. Open the **Auxiliary Pane** (top right), click **Implementation Plan**,
   read it, click **Proceed**, allow permissions as they come.
3. When it finishes you get a Walkthrough and file diffs. Click a file to read
   it and leave comments. Sometimes there is no Proceed button and the agent
   just continues.

Kit version of the same exercise:

```text
/plan Add a tests folder with pytest tests for run_model and HTTP smoke tests for the Flask and FastAPI apps.
```

## Step 8. Antigravity IDE

1. In the Auxiliary Pane menu choose **Open IDE**. Confirm the launch warning.
2. You get a file tree, an editor and an **Agent Panel** for chatting about the
   code. Only works if you installed the IDE in Step 2.

## Step 9. Skills

A skill is a folder with a `SKILL.md` (plus optional `scripts/`, `references/`,
`assets/`). It loads only when a request matches its description.

- Global skills: `~/.gemini/config/skills/`
- Project skills: `<repo>/.agents/skills/`

Codelab exercise, a code-review skill:

1. In the project folder create `.agents/skills/code-review/SKILL.md`
   (PowerShell: `New-Item -ItemType Directory -Force .agents\skills\code-review`).
2. Front matter: `name: code-review` and a description such as "Reviews code
   changes for bugs, style issues and best practices. Use when reviewing PRs or
   checking code quality." Body: a checklist (correctness, edge cases, style,
   performance) and how to phrase feedback (be specific, explain why, suggest
   alternatives).
3. Create a deliberately messy `demo_bad_code.py`, then in a new conversation:

   ```text
   review the @demo_bad_code.py file
   ```

   The agent should announce it is using the code-review skill.

Kit idea: a `ui-contract` skill that checks `run_model` still returns the five
keys every UI reads whenever someone edits `shared/demo_logic.py`.

## Step 10. Where next

- Next codelab, deploying with Antigravity:
  https://codelabs.developers.google.com/build-and-deploy-gcp-with-antigravity
- Docs: https://antigravity.google/docs/home
- Use cases: https://antigravity.google/use-cases
- Feedback on the product: **Settings** then **Provide Feedback**.

---

Based on Google's codelab, licensed CC BY 4.0 (code samples Apache 2.0).
Rewritten and shortened here; the kit-specific prompts are ours.
