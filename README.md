<div align="center">

<img src="assets/logo.svg" width="96" height="96" alt="See All Things logo" />

<h1>See All Things</h1>

<p><strong>让 AI 写代码不再是黑盒。</strong></p>

<p>
  一个按对话常开的架构讲解插件/技能：用强绑定真实代码的 Mermaid 图、一句设计取舍，<br />
  以及持续演进的全景文档，帮你在完成任务的同时真正看懂项目。
</p>

<p>
  <a href="README.md"><strong>简体中文</strong></a> &nbsp;·&nbsp;
  <a href="README.en.md">English</a> &nbsp;·&nbsp;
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

## 一句话让 AI 帮你安装

复制下面这句话发给你的 AI 编程助手即可（无需记路径，各平台详细路径见 [Releases](https://github.com/YuLing-YL/see-all-things/releases)）：

> **帮我安装 `https://github.com/YuLing-YL/see-all-things`，按你的平台配置好并告诉我怎么用。**

---

## 为什么做这个？

用 AI 写代码很容易陷入一种隐蔽的困境：**任务跑通了，但脑子里是空的。**

- 短期改小功能很爽，项目一大或要自己排查问题时却无从下手；
- 如果写成全局强规则，赶工时又会被冗长的原理说明和废话流程图刷屏；
- 如果只靠一次提示词“口头约定”，聊久了或压缩上下文后 AI 很快就忘了。

**See All Things** 的解法是：**按对话按需常开、自适应详略、图与代码强绑定。**

---

## 核心特性

<table>
  <tr>
    <td width="50%">
      <strong>🔄 会话级常开，不串会话、不失忆</strong><br />
      在 Antigravity 中通过 <code>Skill + PreInvocation Hook</code> 按 <code>conversationId</code> 持久化开关状态，长对话也不丢；在其他 Agent 中通过 Skill 上下文无缝保持常开。
    </td>
    <td width="50%">
      <strong>🎚️ 三档自适应详略</strong><br />
      改文案/样式只说 1～2 句话不刷图；逻辑改动给局部增量图 + 1 句设计取舍；架构级大改动自动同步更新全景文档。
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🔗 强绑定真实代码的 Mermaid 图</strong><br />
      按场景选 <code>flowchart</code> / <code>sequenceDiagram</code> / <code>stateDiagram-v2</code> / <code>erDiagram</code>，节点标注真实文件名或函数名，附带可点击 <code>file://</code> 链接。
    </td>
    <td width="50%">
      <strong>🧠 可选防“假懂”小测（<code>--quiz</code>）</strong><br />
      关键改动结尾抛出 1 个结合图示的直觉检验题，帮你确认自己是真的看懂了，而不是“以为看懂了”。
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🟢🟡🔴 Before / After 差异图</strong><br />
      通过 Mermaid <code>classDef</code> 高亮新增、修改与移除（虚线）的节点与连线，一眼看清本次到底改了哪条链路。
    </td>
    <td width="50%">
      <strong>🗺️ 交互式单文件 HTML 视图（<code>--ui</code>）</strong><br />
      零外部依赖的 <code>architecture-map.html</code>：支持搜索、分层/变更筛选、点击高亮上下游依赖、亮/暗主题切换与风险提示。
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>💥 风险雷达（Blast Radius）</strong><br />
      逻辑或架构改动时，自动列出受影响的上下游调用文件与回归测试关注点，避免“改 A 炸 B”。
    </td>
    <td width="50%">
      <strong>🎯 新手 / 资深视角（<code>--level</code>）</strong><br />
      <code>beginner</code> 用通俗类比讲透概念；<code>senior</code> 跳过基础，直奔不变量、边界条件与设计取舍。
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>📝 决策日志自动沉淀（ADR）</strong><br />
      重大架构改动时自动往 <code>docs/architecture-decisions.md</code> 追加 3～5 行轻量记录：日期 + 改了什么 + 为什么没选另一方案。
    </td>
    <td width="50%">
      <strong>⚡ Hook 自动感知大改动</strong><br />
      通过 <code>PostToolUse</code> 钩子统计本轮修改文件数，跨 ≥3 个文件或改动核心配置时自动提醒补画差异图并同步全景文档。
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>📋 PR 讲解卡片（<code>--pr</code>）</strong><br />
      基于 <code>git diff</code> 一键生成带 Mermaid 差异图、风险点与测试清单的 PR 描述，直接复制粘贴。
    </td>
    <td width="50%">
      <strong>📚 错题本 &amp; 一键安装脚本</strong><br />
      <code>--quiz</code> 自动记录未掌握概念并适时复习；内置零依赖 <code>install.sh</code> 自动探测本机 Agent 并完成软链。
    </td>
  </tr>
</table>

---

## 快捷指令

| 指令 | 作用 |
| :--- | :--- |
| `/see-all` | 在当前对话开启常开模式；首次开启自动生成 `architecture-overview.md` |
| `/see-all off` | 关闭当前对话的常开模式 |
| `/see-all --quiz` | 开启模式并打开关键改动后的小测提问 |
| `/see-all --quiz off` | 关闭小测提问，保留 `/see-all` 模式 |
| `/see-all --level beginner\|senior\|balanced` | 切换讲解视角（新手类比 / 资深取舍与边界 / 默认平衡） |
| `/see-all --ui` | 生成零依赖交互式单文件 HTML 架构图（`architecture-map.html`） |
| `/see-all --pr` | 基于 `git diff` 生成可复制粘贴的 PR 讲解卡片（差异图 + 风险 + 测试清单） |
| `/see-all --full` | 重新扫描项目并从头生成 `architecture-overview.md` |
| `/see-all --deep` | 仅对本轮做深度讲解（方案对比 + 边界情况 + 1 道小测） |

> 在不支持斜杠命令的 Agent 中，直接说“开启 see-all 模式”或“关闭 see-all”同样生效。

---

## 手动安装（多 Agent 支持）

先克隆仓库：

```bash
git clone https://github.com/YuLing-YL/see-all-things.git
cd see-all-things
./install.sh          # 自动检测本机已安装的 Agent 并完成软链（可加 --dry-run 预览）
```

然后按你使用的 Agent 选择对应方式（完整路径说明也会随版本发布在 [GitHub Releases](https://github.com/YuLing-YL/see-all-things/releases)）：

<details>
<summary><strong>Antigravity</strong>（完整版：Skill + PreInvocation Hook）</summary>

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

<details>
<summary><strong>其他支持 Agent Skills 的工具</strong>（Cursor / Windsurf / Cline 等）</summary>

将本仓库中的 `skills/see-all` 目录软链或复制到该工具对应的 skills 目录即可（通常是项目级 `.agents/skills/see-all` 或用户级目录）。
</details>

---

## 工作原理

```mermaid
flowchart LR
    U["用户输入 /see-all"] --> S["skills/see-all/SKILL.md"]
    S --> T["scripts/toggle_state.py"]
    T --> J[("scratch/see_all_state.json")]
    H["hooks/pre_invocation.py<br/>(invocationNum == 0)"] --> J
    H -->|"enabled == true"| M["注入极短 systemMessage 提醒"]
    M --> A["生成增量 Mermaid 图<br/>+ file:// 链接 + 设计取舍"]
    S -.->|"首次开启 / 大改动"| D["architecture-overview.md"]
```

- 全部脚本仅依赖 **Python 3 标准库**，零第三方包。
- Hook 内置 **fail-open** 保护：任何解析错误或字段缺失都会安静输出 `{}`，绝不阻塞正常对话。

---

## 目录结构

```text
see-all-things/
├── plugin.json                      # 插件清单
├── hooks.json                       # Antigravity PreInvocation 钩子配置
├── install.sh                       # 自动探测本机 Agent 并软链安装（支持 --dry-run）
├── assets/
│   └── logo.svg                     # 矢量图标
├── hooks/
│   ├── pre_invocation.py            # 按对话状态轻量注入提醒（fail-open）
│   └── post_tool_use.py             # 自动感知多文件 / 核心配置大改动
└── skills/
    └── see-all/
        ├── SKILL.md                 # /see-all 指令规范、差异图、ADR、PR 卡片与跨宿主兜底
        ├── templates/
        │   └── architecture-ui.html # 零依赖交互式单文件 HTML 架构图模板
        └── scripts/
            ├── toggle_state.py      # 会话级状态读写脚本（on/off/quiz/level/clear-sync）
            └── quiz_log.py          # --quiz 错题本 / 掌握度追踪脚本
```

---

## License

MIT
