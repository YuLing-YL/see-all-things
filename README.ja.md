<div align="center">

<img src="assets/logo.svg" width="96" height="96" alt="See All Things logo" />

<h1>See All Things</h1>

<p><strong>AI コーディングをブラックボックスにしない。</strong></p>

<p>
  会話ごとに常時オンにできるアーキテクチャ解説プラグイン / スキル。<br />
  コードに紐づいた Mermaid 図・設計トレードオフ・継続更新される全体ドキュメントで、理解しながら開発を進められます。
</p>

<p>
  <a href="README.md">简体中文</a> &nbsp;·&nbsp;
  <a href="README.en.md">English</a> &nbsp;·&nbsp;
  <a href="README.ja.md"><strong>日本語</strong></a>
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

## 一言で AI にインストールさせる

この一文を AI コーディングエージェントに送るだけです（各エージェントの正確なパスは [Releases](https://github.com/YuLing-YL/see-all-things/releases) に記載）：

> **`https://github.com/YuLing-YL/see-all-things` をあなたの環境に合わせてインストールし、使い方を教えてください。**

---

## コマンド

| コマンド | 説明 |
| :--- | :--- |
| `/see-all` | この会話で常時モードを有効化（初回は `architecture-overview.md` を自動生成） |
| `/see-all off` | この会話の常時モードを無効化 |
| `/see-all --quiz` | 主要な変更の後に理解度確認の質問を 1 つ表示 |
| `/see-all --quiz off` | 質問モードのみオフ（`/see-all` は継続） |
| `/see-all --level beginner\|senior\|balanced` | 解説レベル切替（初心者向け比喩 / シニア向け設計意図と境界条件 / 標準） |
| `/see-all --ui` | 依存ゼロのインタラクティブ HTML アーキテクチャ図を生成 |
| `/see-all --pr` | `git diff` からそのまま貼れる PR サマリーカードを生成 |
| `/see-all --full` | プロジェクトを再スキャンして `architecture-overview.md` を再生成 |
| `/see-all --deep` | 今回のターンのみ詳細解説（代替案・エッジケース・質問 1 問） |

---

## 手動インストール

```bash
git clone https://github.com/YuLing-YL/see-all-things.git
cd see-all-things
./install.sh          # インストール済みエージェントを自動検出（--dry-run 対応）
```

<details>
<summary><strong>Antigravity</strong>（フル版：Skill + PreInvocation Hook）</summary>

```bash
mkdir -p ~/.gemini/config/plugins
ln -sfn "$(pwd)" ~/.gemini/config/plugins/see-all-things
```
</details>

<details>
<summary><strong>Claude Code</strong>（Skill 版）</summary>

```bash
mkdir -p ~/.claude/skills
ln -sfn "$(pwd)/skills/see-all" ~/.claude/skills/see-all
```
</details>

<details>
<summary><strong>OpenAI Codex CLI</strong>（Skill 版）</summary>

```bash
mkdir -p ~/.codex/skills
ln -sfn "$(pwd)/skills/see-all" ~/.codex/skills/see-all
```
</details>

<details>
<summary><strong>WorkBuddy</strong>（Skill 版）</summary>

```bash
mkdir -p ~/.workbuddy/skills
ln -sfn "$(pwd)/skills/see-all" ~/.workbuddy/skills/see-all
```
</details>

---

## 仕組み

```mermaid
flowchart LR
    U["/see-all を実行"] --> S["skills/see-all/SKILL.md"]
    S --> T["scripts/toggle_state.py"]
    T --> J[("scratch/see_all_state.json")]
    H["hooks/pre_invocation.py<br/>(invocationNum == 0)"] --> J
    H -->|"enabled == true"| M["短い systemMessage を注入"]
    M --> A["差分 Mermaid 図<br/>+ file:// リンク + 設計意図"]
    S -.->|"初回 / 大規模変更"| D["architecture-overview.md"]
```

- **Python 3 標準ライブラリのみ**で動作し、外部依存ゼロ。
- Hook は **fail-open** 設計で、エラー時は `{}` を返して通常の会話を妨げません。

---

## License

MIT
