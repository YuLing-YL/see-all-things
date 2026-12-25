<p align="center">
  <img src="assets/logo.svg" width="96" height="96" alt="See All Things logo" />
</p>

<h1 align="center">See All Things</h1>

<p align="center">
  <strong>让 AI 写代码不再是黑盒。</strong><br />
  一个按对话常开的架构讲解插件：用强绑定真实代码的 Mermaid 图、一句设计取舍，以及一份持续演进的全景文档，帮你在完成任务的同时真正看懂项目。
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-0.1.0-34D399?style=flat-square" />
  <img alt="Antigravity" src="https://img.shields.io/badge/Antigravity-Skill%20%2B%20Hook-60A5FA?style=flat-square" />
  <img alt="WorkBuddy" src="https://img.shields.io/badge/WorkBuddy-Skill-A78BFA?style=flat-square" />
  <img alt="Dependencies" src="https://img.shields.io/badge/deps-Python%20stdlib%20only-111827?style=flat-square" />
</p>

---

## 一句话让 AI 帮你安装

直接把下面这句话复制发给你的 AI 助手即可：

> **请帮我安装 `https://github.com/YuLing-YL/see-all-things`：克隆仓库后，如果你是 Antigravity，请将整个仓库软链到 `~/.gemini/config/plugins/see-all-things`；如果你是 WorkBuddy，请将仓库中的 `skills/see-all` 软链到 `~/.workbuddy/skills/see-all`。安装完成后告诉我如何验证。**

如果 AI 支持自动识别宿主，也可以更短：

> **帮我从 `https://github.com/YuLing-YL/see-all-things` 安装 `see-all-things` 插件/技能（Antigravity 链接到 `~/.gemini/config/plugins/see-all-things`，WorkBuddy 将 `skills/see-all` 链接到 `~/.workbuddy/skills/see-all`）。**

---

## 为什么做这个？

用 AI 写代码很容易陷入一种隐蔽的困境：**任务跑通了，但脑子里是空的。**

- 短期改小功能很爽，项目一大或要自己排查问题时却无从下手；
- 如果做成全局强规则（always-on），赶工时又会被冗长的原理说明和废话流程图刷屏；
- 如果只靠一次提示词“口头约定”，聊久了或者压缩上下文后 AI 很快就忘了。

**See All Things** 的解法是：**按对话按需常开、自适应详略、图与代码强绑定。**

---

## 核心特性

### 1. 会话级常开，不串会话、不失忆
- **Antigravity（Skill + `PreInvocation` Hook）**：开关状态按 `conversationId` 持久化在 `<Artifact Directory>/scratch/see_all_state.json`。每轮对话开始时（`invocationNum == 0`），Hook 仅注入一条极短的提醒，不污染其他对话，也不会在长对话中遗忘。
- **WorkBuddy（Skill 兼容模式）**：无需额外 Hook 即可工作，通过对话上下文保持常开，全景文档默认沉淀到当前项目的 `docs/architecture-overview.md`（或 `./architecture-overview.md`）。

### 2. 三档自适应详略，不吵不费 Token
| 改动类型 | 输出策略 |
| :--- | :--- |
| **首次开启 / `--full`** | 生成完整项目全景文档（架构图 + 核心链路 + 模块表 + 关键设计取舍），聊天里只放精简摘要与链接 |
| **逻辑 / 模块改动** | 聊天中输出聚焦的**局部增量 Mermaid 图**（5～12 个节点）+ 可点击 `file://` 代码链接 + **1 句设计取舍** |
| **微小改动**（改文案/样式/typo） | 只用 **1～2 句话**说明，**跳过画图** |
| **架构级大改动** | 输出增量图，并同步更新全景文档 `architecture-overview.md` |

### 3. 图必须“有用”且“能对上代码”
- 按场景选图型：模块依赖用 `flowchart`、调用链/异步流程用 `sequenceDiagram`、状态流转用 `stateDiagram-v2`、数据结构用 `erDiagram`。
- 节点必须标注**真实文件名、类名或函数名**（例如 `auth.ts: verifyToken()`），拒绝 `前端 -> 后端 -> 数据库` 这类空泛框图。

### 4. 可选的防“假懂”小测（`--quiz`）
看图很容易产生“我好像看懂了”的错觉。开启 `/see-all --quiz` 后，AI 会在关键改动结尾抛出 **1 个结合图示的直觉检验题**（例如：*如果这个接口并发调用两次，图里的哪个节点会先出问题？*）。

---

## 快捷指令

| 指令 | 作用 |
| :--- | :--- |
| `/see-all` | 在当前对话开启常开模式；首次开启自动生成 `architecture-overview.md` |
| `/see-all off` | 关闭当前对话的常开模式 |
| `/see-all --quiz` | 开启模式并打开关键改动后的小测提问 |
| `/see-all --quiz off` | 关闭小测提问，保留 `/see-all` 模式 |
| `/see-all --full` | 重新扫描项目并从头生成 `architecture-overview.md` |
| `/see-all --deep` | 仅对本轮做深度讲解（方案对比 + 边界情况 + 1 道小测） |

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

- 全部脚本仅使用 **Python 3 标准库**，零第三方依赖。
- Hook 内置 **fail-open** 保护：任何解析错误或字段缺失都会安静输出 `{}`，绝不阻塞正常对话。

---

## 手动安装

```bash
git clone https://github.com/YuLing-YL/see-all-things.git
cd see-all-things
```

**Antigravity**（Skill + Hook 完整版）：

```bash
mkdir -p ~/.gemini/config/plugins
ln -sfn "$(pwd)" ~/.gemini/config/plugins/see-all-things
```

**WorkBuddy**（Skill 版）：

```bash
mkdir -p ~/.workbuddy/skills
ln -sfn "$(pwd)/skills/see-all" ~/.workbuddy/skills/see-all
```

> 使用软链接的好处是之后只需 `git pull`，插件/技能就会自动更新。若 UI 缓存未刷新，重启应用即可看到。

---

## 目录结构

```text
see-all-things/
├── plugin.json                      # 插件清单
├── hooks.json                       # Antigravity PreInvocation 钩子配置
├── assets/
│   └── logo.svg                     # 矢量图标
├── hooks/
│   └── pre_invocation.py            # 按对话状态轻量注入提醒（fail-open）
└── skills/
    └── see-all/
        ├── SKILL.md                 # /see-all 指令规范、自适应详略与跨宿主兜底
        └── scripts/
            └── toggle_state.py      # 会话级状态读写脚本（on/off/quiz/set-overview）
```

---

## License

MIT
