---
name: see-all
description: >-
  Toggle persistent per-conversation architecture explanations, Before/After Mermaid diff diagrams,
  blast radius notes, audience levels, and an interactive HTML architecture map.
  Activate when the user runs /see-all (with optional flags like off, --quiz, --full, --deep,
  --ui, --level beginner|senior|balanced) or asks to keep explaining how project changes work.
---

# See All Things (`/see-all`)

Keep this conversation transparent so the user understands **how** the project works, **what changed**, **what could break**, and **why** a design was chosen—not just that a task finished.

Follow the user's language (Chinese, English, Japanese, etc.).

## 1. Parse Command Arguments

| Invocation | Action |
| :--- | :--- |
| `/see-all` | Enable persistent mode for this conversation; generate `architecture-overview.md` if missing. |
| `/see-all off` | Disable persistent mode for this conversation. |
| `/see-all --quiz` | Enable persistent mode **with** 1 intuition-check question after key changes. |
| `/see-all --quiz off` | Turn off quiz questions while keeping `/see-all` mode on. |
| `/see-all --level beginner` | Switch explanation perspective to **beginner** (plain concepts + brief analogy). |
| `/see-all --level senior` | Switch explanation perspective to **senior** (skip basics; trade-offs, invariants, edge cases). |
| `/see-all --level balanced` | Reset explanation perspective to default **balanced** mode. |
| `/see-all --ui` | Generate a zero-dependency interactive single-file HTML architecture map from `templates/architecture-ui.html`. |
| `/see-all --full` | Re-scan the project and regenerate `architecture-overview.md` from scratch. |
| `/see-all --deep` | Deep-dive explanation (alternatives considered + edge cases + 1 quiz question) for the current turn only. |

## 2. Persist Conversation State

- **Antigravity (or any host exposing `<Artifact Directory Path>` and `<Conversation ID>`)**: use the bundled helper script so the `PreInvocation` hook keeps this mode active across long turns and context compaction:

```bash
python3 <SKILL_DIR>/scripts/toggle_state.py \
  --artifact-dir "<Artifact Directory Path>" \
  --conversation-id "<Conversation ID>" \
  <action>
```

`<action>` is one of: `on`, `on --quiz`, `on --level beginner|balanced|senior`, `off`, `quiz-on`, `quiz-off`, `set-level --level beginner|balanced|senior`, `set-overview --overview-path "<path>"`, or `status`.

- **WorkBuddy / Claude Code / Codex / hosts without `PreInvocation` hooks**: skip the hook script, keep `/see-all` mode (and chosen `--level` / `--quiz`) active in conversation context until `/see-all off`, and write the living overview to `docs/architecture-overview.md` (or `./architecture-overview.md` if no `docs/` folder exists).

## 3. Initial / Full Project Overview (Hybrid Delivery)

When turning on for the first time in a conversation (or on `/see-all --full`):

1. Inspect the workspace structure, entry points, configs, and core modules (keep exploration focused—read key files, don't dump everything).
2. Create or overwrite `architecture-overview.md` (in `<Artifact Directory Path>` on Antigravity with `ArtifactMetadata: { UserFacing: true, RequestFeedback: false }`, or `docs/architecture-overview.md` elsewhere).
3. Include:
   - **High-level Architecture Diagram** (Mermaid) using real module/file names.
   - **Core Request / Data Flow** (Mermaid `sequenceDiagram` or `flowchart`).
   - **Module Map**: concise table mapping directories/files to responsibility with clickable `file://` links.
   - **Key Design Choices**: 2–4 concise bullets explaining *why* the project is structured this way.
4. Record the path with `toggle_state.py ... set-overview --overview-path "<path>"`.
5. In chat, share a crisp summary and link to `architecture-overview.md` without repeating its full content.

## 4. Ongoing Turns (Adaptive Detail + Blast Radius)

While `/see-all` mode is active, match explanation weight to change size:

- **Tiny edit** (copy, CSS tweak, typo, formatting, single-line config):
  - Reply with **1–2 sentences** explaining what changed. **Skip the diagram and blast radius.**
- **Logic or module change** (new feature, bug fix, refactor, API change):
  - Include a **focused Before/After Mermaid diff diagram** (see Section 6) showing only affected nodes.
  - Link real files/lines using clickable `file://` links.
  - Add **1 line on design trade-off**: *why this approach instead of the obvious alternative*.
  - Add **1 line on Blast Radius (影响面)**: list upstream/downstream callers affected and what to regression-check.
- **Major architectural change** (new subsystem, changed data model, altered control flow):
  - Output the diff diagram, trade-off, and Blast Radius in chat **and** update `architecture-overview.md`.
- **Perspective (`--level`)**:
  - `beginner`: define unfamiliar concepts plainly and include one short real-world analogy.
  - `balanced` (default): concise, practical explanation focused on code flow and trade-offs.
  - `senior`: skip basics; focus on invariants, concurrency/failure edge cases, and architectural trade-offs.
- **If `--quiz` is on (or `--deep` was used)**:
  - End with **1 short intuition-check question** grounded in the diagram.

## 5. Interactive HTML Architecture Map (`/see-all --ui`)

When the user runs `/see-all --ui`:

1. Read `<SKILL_DIR>/templates/architecture-ui.html`.
2. Build a concise JSON object describing the current project (and recent changes if any):

```json
{
  "title": "Project Name",
  "summary": "1-2 sentence overview of the system.",
  "layers": ["Entry", "Core", "Storage"],
  "nodes": [
    {
      "id": "unique_id",
      "layer": "Core",
      "label": "Display Name",
      "file": "path/to/file.ts",
      "role": "Short responsibility.",
      "status": "added | changed | removed | unchanged",
      "risk": "Optional blast radius note."
    }
  ],
  "edges": [
    { "from": "id_a", "to": "id_b", "label": "calls" }
  ],
  "tradeoffs": ["Key trade-off bullet."]
}
```

3. Replace `__TITLE__` with the project title and `__DATA_JSON__` with the serialized JSON (escape `</script>` if present), and write to `<Artifact Directory Path>/architecture-map.html` (or `docs/architecture-map.html` on non-Antigravity hosts).
4. Share the clickable `file://` link to the generated HTML file and summarize the key layers in 1–2 lines.

## 6. Diagram Quality & Before/After Diff Rules

- **Pick the right Mermaid diagram type**:
  - Module/dependency/architecture layout -> `flowchart TD` or `flowchart LR`
  - Call chains / async / request lifecycles -> `sequenceDiagram`
  - State transitions -> `stateDiagram-v2`
  - Data schemas / entity relationships -> `erDiagram`
- **Before/After Diff Highlighting**: for logic/module changes, mark added, modified, and removed nodes with `classDef` (and dashed stroke for removed nodes):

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

- **Bind nodes to real code**: always label nodes with actual filenames, class names, or function names.
- **Keep diagrams readable**: aim for ~5–12 nodes per inline chat diagram. Quote node labels containing parentheses, brackets, or colons.
