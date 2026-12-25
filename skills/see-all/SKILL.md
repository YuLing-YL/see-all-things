---
name: see-all
description: >-
  Toggle persistent per-conversation architecture explanations, Before/After Mermaid diff diagrams,
  blast radius alerts, audience levels, interactive HTML architecture maps, ADR logs, PR summary
  cards, and quiz mastery tracking. Activate when the user runs /see-all (with optional flags like
  off, --quiz, --full, --deep, --ui, --pr, --level beginner|senior|balanced).
---

# See All Things (`/see-all`)

Keep this conversation transparent so the user understands **how** the project works, **what changed**, **what could break**, and **why** a design was chosen—not just that a task finished.

Follow the user's language (Chinese, English, Japanese, etc.).

## 1. Parse Command Arguments

| Invocation | Action |
| :--- | :--- |
| `/see-all` | Enable persistent mode for this conversation; generate `architecture-overview.md` if missing. |
| `/see-all off` | Disable persistent mode for this conversation. |
| `/see-all --quiz` | Enable persistent mode **with** 1 intuition-check question after key changes (tracks weak spots). |
| `/see-all --quiz off` | Turn off quiz questions while keeping `/see-all` mode on. |
| `/see-all --level beginner` | Switch perspective to **beginner** (plain concepts + brief analogy). |
| `/see-all --level senior` | Switch perspective to **senior** (skip basics; trade-offs, invariants, edge cases). |
| `/see-all --level balanced` | Reset perspective to default **balanced** mode. |
| `/see-all --ui` | Generate a zero-dependency interactive single-file HTML architecture map from `templates/architecture-ui.html`. |
| `/see-all --pr` | Generate a copy-paste-ready PR summary card from `git diff` (diff diagram + Blast Radius + test checklist). |
| `/see-all --full` | Re-scan the project and regenerate `architecture-overview.md` from scratch. |
| `/see-all --deep` | Deep-dive explanation (alternatives considered + edge cases + 1 quiz question) for the current turn only. |

## 2. Persist Conversation State

- **Antigravity (or any host exposing `<Artifact Directory Path>` and `<Conversation ID>`)**: use the bundled scripts so `PreInvocation` and `PostToolUse` hooks keep this mode reliable across long turns:

```bash
# Toggle state / level / quiz / clear auto-sync flag
python3 <SKILL_DIR>/scripts/toggle_state.py \
  --artifact-dir "<Artifact Directory Path>" \
  --conversation-id "<Conversation ID>" \
  <action>

# Track quiz mastery (when --quiz is active)
python3 <SKILL_DIR>/scripts/quiz_log.py \
  --artifact-dir "<Artifact Directory Path>" \
  --conversation-id "<Conversation ID>" \
  <add|list|resolve> --topic "<concept>" [--note "<why>"]
```

`<action>` is one of: `on`, `on --quiz`, `on --level beginner|balanced|senior`, `off`, `quiz-on`, `quiz-off`, `set-level --level beginner|balanced|senior`, `set-overview --overview-path "<path>"`, `clear-sync`, or `status`.

- **Auto-detection**: The `PostToolUse` hook records modified files in `touchedFiles` and sets `needsOverviewSync: true` whenever `>= 3` files or a core config file changes. After updating the diagram / overview, run `toggle_state.py ... clear-sync` to reset the flag.
- **WorkBuddy / Claude Code / Codex / hosts without hooks**: keep `/see-all` mode (and chosen `--level` / `--quiz`) active in conversation context until `/see-all off`, and write living docs to `docs/architecture-overview.md` and `docs/architecture-decisions.md`.

## 3. Initial / Full Project Overview (Hybrid Delivery)

When turning on for the first time in a conversation (or on `/see-all --full`):

1. Inspect the workspace structure, entry points, configs, and core modules (stay focused).
2. Create or overwrite `architecture-overview.md` (in `<Artifact Directory Path>` on Antigravity with `ArtifactMetadata: { UserFacing: true, RequestFeedback: false }`, or `docs/architecture-overview.md` elsewhere).
3. Include:
   - **High-level Architecture Diagram** (Mermaid) using real module/file names.
   - **Core Request / Data Flow** (Mermaid `sequenceDiagram` or `flowchart`).
   - **Module Map**: concise table mapping directories/files to responsibility with clickable `file://` links.
   - **Key Design Choices**: 2–4 concise bullets explaining *why* the project is structured this way.
4. Record the path with `toggle_state.py ... set-overview --overview-path "<path>"`.
5. In chat, share a crisp summary and link to `architecture-overview.md` without repeating its full content.

## 4. Ongoing Turns (Adaptive Detail + Blast Radius + ADR)

While `/see-all` mode is active, match explanation weight to change size:

- **Tiny edit** (copy, CSS tweak, typo, formatting, single-line config):
  - Reply with **1–2 sentences**. **Skip diagram, Blast Radius, and ADR.**
- **Logic or module change** (new feature, bug fix, refactor, API change):
  - Include a **focused Before/After Mermaid diff diagram** (see Section 7).
  - Link real files/lines with clickable `file://` links.
  - Add **1 line on design trade-off** (*why this approach instead of the obvious alternative*).
  - Add **1 line on Blast Radius**: upstream/downstream callers affected and regression checks.
- **Major architectural change** (new subsystem, changed data model, altered control flow, or `[AUTO-DETECT]` flag triggered):
  - Output diff diagram, trade-off, and Blast Radius in chat.
  - Update `architecture-overview.md`.
  - **Append a 3–5 line ADR entry** to `docs/architecture-decisions.md` (create the file if missing):
    ```markdown
    ## YYYY-MM-DD — <Short Decision Title>
    - **Change**: <what changed and which files>
    - **Why**: <key reason / constraint>
    - **Not chosen**: <alternative skipped and why>
    ```
  - Clear the auto-sync flag via `toggle_state.py ... clear-sync`.
- **Perspective (`--level`)**:
  - `beginner`: define unfamiliar concepts plainly + one short analogy.
  - `balanced` (default): concise, practical code flow and trade-offs.
  - `senior`: skip basics; invariants, concurrency/failure edge cases, architectural trade-offs.
- **If `--quiz` is on (or `--deep` was used)**:
  - End with **1 short intuition-check question** grounded in the diagram.
  - When the user answers, give brief feedback: if they missed it, record the topic with `quiz_log.py add --topic "..." --note "..."`; once they answer correctly later, mark it mastered with `quiz_log.py resolve --topic "..."`.

## 5. Interactive HTML Architecture Map (`/see-all --ui`)

Read `<SKILL_DIR>/templates/architecture-ui.html`, build the JSON (`title`, `summary`, `layers`, `nodes` with `id/layer/label/file/role/status/risk`, `edges` with `from/to/label`, `tradeoffs`), replace `__TITLE__` and `__DATA_JSON__` (escape `</script>` if present), write to `<Artifact Directory Path>/architecture-map.html` (or `docs/architecture-map.html`), and share the clickable `file://` link.

## 6. PR Summary Card (`/see-all --pr`)

When the user runs `/see-all --pr`:

1. Inspect `git status` and `git diff` (staged + unstaged; or `git diff main...HEAD` if clean).
2. Output a ready-to-paste Markdown PR card containing:
   - **Summary** (2–3 concise bullets)
   - **Before / After Mermaid Diff Diagram** highlighting changed/added/removed nodes
   - **Blast Radius & Risks** (affected callers + edge cases)
   - **Test Checklist** (concrete verification items)

## 7. Diagram Quality & Before/After Diff Rules

- **Pick the right Mermaid diagram type**: `flowchart` (modules/architecture), `sequenceDiagram` (call chains/async), `stateDiagram-v2` (state machines), `erDiagram` (data schemas).
- **Before/After Diff Highlighting**:

```mermaid
flowchart LR
    A["old.ts: handle()"] -.-> R["legacyCache.ts"]
    A --> N["newGuard.ts: validate()"]
    classDef added fill:#d1fae5,stroke:#059669,color:#065f46
    classDef changed fill:#fef3c7,stroke:#d97706,color:#92400e
    classDef removed fill:#fee2e2,stroke:#dc2626,color:#991b1b,stroke-dasharray: 4 3
    class N added
    class A changed
    class R removed
```

- **Bind nodes to real code** and keep inline chat diagrams compact (~5–12 nodes). Quote labels containing parentheses, brackets, or colons.
