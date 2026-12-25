<div align="center">

<img src="assets/logo.svg" width="96" height="96" alt="See All Things logo" />

<h1>See All Things</h1>

<p><strong>Stop letting AI code stay a black box.</strong></p>

<p>
  A per-conversation architecture explainer plugin &amp; skill: code-grounded Mermaid diagrams,<br />
  concise design trade-offs, and a living overview doc so you actually understand what gets built.
</p>

<p>
  <a href="README.md">简体中文</a> &nbsp;·&nbsp;
  <a href="README.en.md"><strong>English</strong></a> &nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>
</p>

<p>
  <a href="https://github.com/YuLing-YL/see-all-things/releases"><img alt="Release" src="https://img.shields.io/badge/release-v0.3.0-34D399?style=flat-square" /></a>
  <img alt="Antigravity" src="https://img.shields.io/badge/Antigravity-Skill%20%2B%20Hook-60A5FA?style=flat-square" />
  <img alt="Agents" src="https://img.shields.io/badge/Works%20with-Claude%20Code%20%7C%20Codex%20%7C%20WorkBuddy-A78BFA?style=flat-square" />
  <img alt="Dependencies" src="https://img.shields.io/badge/deps-Python%20stdlib%20only-111827?style=flat-square" />
  <img alt="License" src="https://img.shields.io/badge/license-MIT-F59E0B?style=flat-square" />
</p>

</div>

---

## One-Sentence Install

Paste this single line to your AI coding agent (exact per-agent paths are listed in [Releases](https://github.com/YuLing-YL/see-all-things/releases)):

> **Install `https://github.com/YuLing-YL/see-all-things` for your platform and tell me how to use it.**

---

## Why See All Things?

AI coding makes it easy to ship fast while **understanding nothing**:

- Works fine for tiny edits, then falls apart when debugging or scaling up;
- Always-on global rules flood your chat with boilerplate diagrams when you just want to move fast;
- One-off prompt instructions fade away after long conversations or context compaction.

**See All Things** solves this with **per-conversation persistence, adaptive detail, and code-grounded diagrams**.

---

## Key Features

<table>
  <tr>
    <td width="50%">
      <strong>🔄 Persistent Per-Conversation Mode</strong><br />
      On Antigravity, <code>Skill + PreInvocation Hook</code> persists state per <code>conversationId</code> so it never forgets. On other agents, the skill stays active in conversation context.
    </td>
    <td width="50%">
      <strong>🎚️ Adaptive Detail</strong><br />
      Tiny edits get 1–2 sentences (no diagram). Logic changes get a focused delta diagram + 1-line trade-off. Major changes also update the living overview doc.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🔗 Code-Grounded Mermaid Diagrams</strong><br />
      Picks the right diagram type (<code>flowchart</code>, <code>sequenceDiagram</code>, <code>stateDiagram-v2</code>, <code>erDiagram</code>) and labels nodes with real files/functions plus clickable <code>file://</code> links.
    </td>
    <td width="50%">
      <strong>🧠 Optional Intuition Check (<code>--quiz</code>)</strong><br />
      Ends key changes with 1 short question tied to the diagram to fight the illusion of understanding.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🟢🟡🔴 Before / After Diff Diagrams</strong><br />
      Highlights added, modified, and removed (dashed) nodes with Mermaid <code>classDef</code> so you spot the exact flow delta instantly.
    </td>
    <td width="50%">
      <strong>🗺️ Interactive HTML Map (<code>--ui</code>)</strong><br />
      Zero-dependency single-file <code>architecture-map.html</code> with search, layer/diff filters, upstream/downstream tracing, and light/dark theme toggle.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>💥 Blast Radius Alerts</strong><br />
      Lists affected upstream/downstream callers and regression checks on logic or architectural changes.
    </td>
    <td width="50%">
      <strong>🎯 Beginner / Senior Levels (<code>--level</code>)</strong><br />
      <code>beginner</code> adds plain explanations and analogies; <code>senior</code> focuses on invariants, edge cases, and trade-offs.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>📝 Automatic ADR Decision Log</strong><br />
      Appends concise 3–5 line entries to <code>docs/architecture-decisions.md</code> on major changes (date, what changed, why not the alternative).
    </td>
    <td width="50%">
      <strong>⚡ Auto-Detected Big Edits</strong><br />
      <code>PostToolUse</code> hook flags turns touching ≥3 files or core config files so diagrams and overview docs stay in sync.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>📋 PR Summary Cards (<code>--pr</code>)</strong><br />
      Turns <code>git diff</code> into a paste-ready PR description with a Mermaid diff diagram, blast radius, and test checklist.
    </td>
    <td width="50%">
      <strong>📚 Quiz Log &amp; <code>install.sh</code></strong><br />
      Tracks weakly understood <code>--quiz</code> topics for later review, and ships a zero-dependency <code>install.sh</code> auto-detector.
    </td>
  </tr>
</table>

---

## Commands

| Command | Action |
| :--- | :--- |
| `/see-all` | Enable persistent mode; creates `architecture-overview.md` on first run |
| `/see-all off` | Disable persistent mode for this conversation |
| `/see-all --quiz` | Enable mode with 1 intuition-check question after key changes |
| `/see-all --quiz off` | Disable quiz questions while keeping `/see-all` on |
| `/see-all --level beginner\|senior\|balanced` | Switch perspective (beginner analogy / senior trade-offs / balanced default) |
| `/see-all --ui` | Generate a zero-dependency interactive HTML architecture map |
| `/see-all --pr` | Generate a paste-ready PR summary card from `git diff` |
| `/see-all --full` | Re-scan the project and regenerate `architecture-overview.md` |
| `/see-all --deep` | Deep-dive explanation for the current turn only |

---

## Manual Setup

```bash
git clone https://github.com/YuLing-YL/see-all-things.git
cd see-all-things
./install.sh          # auto-detect installed agents (supports --dry-run)
```

Exact paths for each agent are also included in every [GitHub Release](https://github.com/YuLing-YL/see-all-things/releases):

<details>
<summary><strong>Antigravity</strong> (Full: Skill + PreInvocation Hook)</summary>

```bash
mkdir -p ~/.gemini/config/plugins
ln -sfn "$(pwd)" ~/.gemini/config/plugins/see-all-things
```
</details>

<details>
<summary><strong>Claude Code</strong> (Skill)</summary>

```bash
mkdir -p ~/.claude/skills
ln -sfn "$(pwd)/skills/see-all" ~/.claude/skills/see-all
```
</details>

<details>
<summary><strong>OpenAI Codex CLI</strong> (Skill)</summary>

```bash
mkdir -p ~/.codex/skills
ln -sfn "$(pwd)/skills/see-all" ~/.codex/skills/see-all
```
</details>

<details>
<summary><strong>WorkBuddy</strong> (Skill)</summary>

```bash
mkdir -p ~/.workbuddy/skills
ln -sfn "$(pwd)/skills/see-all" ~/.workbuddy/skills/see-all
```
</details>

---

## How It Works

```mermaid
flowchart LR
    U["User runs /see-all"] --> S["skills/see-all/SKILL.md"]
    S --> T["scripts/toggle_state.py"]
    T --> J[("scratch/see_all_state.json")]
    H["hooks/pre_invocation.py<br/>(invocationNum == 0)"] --> J
    H -->|"enabled == true"| M["Inject short systemMessage"]
    M --> A["Delta Mermaid diagram<br/>+ file:// links + trade-off"]
    S -.->|"First run / major edit"| D["architecture-overview.md"]
```

- Pure **Python 3 standard library** — zero external dependencies.
- **Fail-open** hook design: always outputs `{}` on malformed input so normal chats are never blocked.

---

## License

MIT
