---
name: see-all
description: >-
  Toggle persistent per-conversation architecture explanations and Mermaid diagrams.
  Activate when the user runs /see-all (with optional flags like off, --quiz, --full, --deep)
  or asks to keep explaining how project changes work with diagrams throughout the conversation.
---

# See All Things (`/see-all`)

Keep this conversation transparent so the user understands **how** the project works and **why** changes are made—not just that a task finished.

Follow the user's language (Chinese or English).

## 1. Parse Command Arguments

| Invocation | Action |
| :--- | :--- |
| `/see-all` | Enable persistent mode for this conversation; generate the initial `architecture-overview.md` artifact if missing (or show a quick status recap if already created). |
| `/see-all off` | Disable persistent mode for this conversation. |
| `/see-all --quiz` | Enable persistent mode **with** 1 intuition-check question after key changes. |
| `/see-all --quiz off` | Turn off quiz questions while keeping `/see-all` mode on. |
| `/see-all --full` | Re-scan the project and regenerate `architecture-overview.md` from scratch. |
| `/see-all --deep` | Keep `/see-all` on and give a deep-dive explanation (alternatives considered + edge cases + 1 quiz question) for the current turn only. |

## 2. Persist Conversation State

- **Antigravity (or any host exposing `<Artifact Directory Path>` and `<Conversation ID>`)**: use the bundled helper script so the `PreInvocation` hook can reliably keep this mode active across long turns and context compaction:

```bash
python3 <SKILL_DIR>/scripts/toggle_state.py \
  --artifact-dir "<Artifact Directory Path>" \
  --conversation-id "<Conversation ID>" \
  <action>
```

`<action>` is one of: `on`, `on --quiz`, `off`, `quiz-on`, `quiz-off`, `set-overview --overview-path "<path>"`, or `status`.

- Use the exact `<Artifact Directory Path>` and `<Conversation ID>` from your environment.
- Locate `<SKILL_DIR>` as the directory containing this `SKILL.md` (i.e. `.../skills/see-all`).
- **WorkBuddy / hosts without `PreInvocation` hooks or `<Artifact Directory Path>`**: skip the hook script, keep `/see-all` mode active in conversation context until the user sends `/see-all off`, and write the living overview to `docs/architecture-overview.md` in the current project (or `./architecture-overview.md` if no `docs/` folder exists).

## 3. Initial / Full Project Overview (Hybrid Delivery)

When turning on for the first time in a conversation (or on `/see-all --full`):

1. Inspect the workspace structure, entry points, configs, and core modules (keep exploration focused—read key files, don't dump everything).
2. Create or overwrite the artifact `<Artifact Directory Path>/architecture-overview.md` (with `ArtifactMetadata`: `UserFacing: true`, `RequestFeedback: false`).
3. Include in `architecture-overview.md`:
   - **High-level Architecture Diagram** (Mermaid) using real module/file names.
   - **Core Request / Data Flow** (Mermaid `sequenceDiagram` or `flowchart`) referencing real functions and files.
   - **Module Map**: a concise table mapping key directories/files to their responsibility, with clickable `file://` links.
   - **Key Design Choices**: 2–4 concise bullets explaining *why* the project is structured this way (and notable trade-offs).
4. Record the artifact path with `toggle_state.py ... set-overview --overview-path "<Artifact Directory Path>/architecture-overview.md"`.
5. In chat, **do not duplicate the entire artifact**. Share a crisp summary, link to `architecture-overview.md`, highlight 1 key diagram if helpful, and mention the toggle commands (`/see-all off`, `/see-all --quiz`, `/see-all --full`, `/see-all --deep`).

## 4. Ongoing Turns (Adaptive Detail)

While `/see-all` mode is active, match explanation weight to the change size:

- **Tiny edit** (copy, CSS tweak, typo, formatting, single-line config):
  - Reply with **1–2 sentences** explaining what changed. **Skip the diagram.**
- **Logic or module change** (new feature, bug fix, refactor, API change):
  - Include a **focused, incremental Mermaid diagram** showing only the affected path/nodes.
  - Link real files/lines using clickable `file://` links.
  - Add **1 line on design trade-off**: *why this approach instead of the obvious alternative*.
- **Major architectural change** (new subsystem, changed data model, altered control flow):
  - Output the focused diagram and trade-off in chat **and** update `architecture-overview.md` so the living overview stays accurate.
- **If `--quiz` is on (or `--deep` was used)**:
  - End with **1 short intuition-check question** grounded in the diagram (e.g., *"If two requests hit `<node>` concurrently, what breaks first?"*).

## 5. Diagram Quality Rules

- **Pick the right Mermaid diagram type**:
  - Module/dependency/architecture layout -> `flowchart TD` or `flowchart LR`
  - Call chains / async / request lifecycles -> `sequenceDiagram`
  - State transitions -> `stateDiagram-v2`
  - Data schemas / entity relationships -> `erDiagram`
- **Bind nodes to real code**: Label nodes with actual filenames, class names, or function names (e.g. `auth.ts:verifyToken()`), never vague placeholders like `Logic -> Helper -> DB`.
- **Keep diagrams readable**: Aim for ~5–12 nodes per inline chat diagram. Quote node labels that contain parentheses, brackets, or colons (e.g. `A["auth.ts: verifyToken()"]`).
- **Explain the delta**: For modifications, visually highlight or clearly mark what is *new* or *changed* in the flow.
