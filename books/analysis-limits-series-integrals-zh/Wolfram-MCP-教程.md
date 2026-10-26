# Wolfram MCP：让 AI 做数学推导更可靠

> 本文整理自 Wolfram 官方项目 WolframResearch/AgentTools 及相关公开资料。
> 目标：为 CodeBuddy 等支持 MCP 的 AI 编程工具接入 Wolfram 计算内核，
> 使 AI 在执行数学推导、符号计算、数值验证时更可靠。

---

## 一、原理简述

MCP（Model Context Protocol）是 AI 与外部工具之间的开放协议。
Wolfram MCP 把 **Wolfram 语言（Mathematica）的计算内核**暴露为 AI 可调用的工具：

- AI 把数学表达式、推导步骤发给 Wolfram 内核；
- 内核做**精确的符号计算**（积分、级数、连分数、极限、恒等式验证等）；
- 结果回到对话中，避免 AI"凭记忆编造公式"。

适合场景：验证公式恒等、求不定积分/定积分、级数与连分数求值、
符号化简、数值高精度验证等。

---

## 二、前置条件

1. **安装 Wolfram 语言**（任选其一）：
   - Wolfram Mathematica（桌面版）
   - Wolfram Engine（免费命令行内核，推荐：`https://www.wolfram.com/engine/`）
   - Wolfram|One（云订阅）

   安装后确认命令可用：在终端执行 `wolframscript` 能进入 Wolfram 语言环境。

2. **安装 AgentTools 包**（Wolfram 官方 MCP 实现，与 Mathematica 一起提供）。
   在 Wolfram 语言环境中执行：
   ```mathematica
   ResourceFunction["GitHubInstall"]["WolframResearch/AgentTools"]
   ```

---

## 三、四种预定义 MCP Server

Wolfram 提供四种 MCP server 配置（见 AgentTools 文档 `docs/servers.md`，
通过 `InstallMCPServer` 安装）：

| Server 名称 | 用途 | 说明 |
|---|---|---|
| `WolframLanguage` | 本地 Wolfram 内核符号计算 | 计算、化简、积分、级数、连分数、数值验证 |
| `Wolfram` | 通用 Wolfram 计算 | 面向对话类客户端的默认配置 |
| `WolframAlpha` | Wolfram|Alpha 知识计算 | 需要 Wolfram|Alpha AppID，适合查函数值、公式等 |
| `WolframChat` | 会话式 Wolfram 助手 | 面向聊天客户端的组合配置 |

> 做数学推导首选 **`WolframLanguage`**（本地内核，可执行任意 Wolfram 代码）；
> 需要知识型问答（如函数表、单位换算、已知常数）时用 **`WolframAlpha`**。

---

## 四、在 CodeBuddy 中配置

CodeBuddy 支持自定义 MCP Server（JSON 配置）。

### 方式一：从 MCP Market 安装（如果已上架）
1. 打开 CodeBuddy Settings（侧栏对话面板右上方）；
2. 切到 **MCP** 标签页；
3. 在 **MCP Market** 中搜索 `Wolfram`，一键安装；
4. 安装成功后应显示绿色状态。

### 方式二：手动添加（自定义配置）
1. 在 MCP 标签页点击 **Add MCP**；
2. 在 JSON 配置文件中添加以下内容（按你的安装方式选择）：

**情况 A：本地 Wolfram Engine / Mathematica（stdio）**
```json
{
  "mcpServers": {
    "wolfram-language": {
      "type": "stdio",
      "command": "wolframscript",
      "args": [
        "-mcp",
        "-server", "WolframLanguage"
      ],
      "description": "Wolfram Language MCP (本地内核符号计算)"
    }
  }
}
```

**情况 B：Wolfram|Alpha 知识计算（需要 AppID）**
```json
{
  "mcpServers": {
    "wolfram-alpha": {
      "type": "stdio",
      "command": "wolframscript",
      "args": [
        "-mcp",
        "-server", "WolframAlpha"
      ],
      "env": {
        "WOLFRAM_ALPHA_APPID": "你的AppID"
      },
      "description": "Wolfram Alpha MCP (知识计算)"
    }
  }
}
```

3. 保存后，点 MCP Server 右侧的 **Try to Run** 验证是否连接成功；
4. 连接成功后，即可在对话中让 AI 调用 Wolfram 工具做数学推导。

> 注意：`command`、`args`、`env` 需按你本机 `wolframscript` 的实际路径与
> AgentTools 版本支持的参数调整。若 `-mcp` 参数不被当前版本识别，请查看
> AgentTools 官方 README 中对应客户端的推荐命令。

---

## 五、常见客户端安装命令（AgentTools 原生支持）

在 Wolfram 语言中执行（等价于在对应客户端中写配置）：

```mathematica
(* 为 Claude Desktop 安装 WolframLanguage server *)
InstallMCPServer["ClaudeDesktop", "WolframLanguage"]

(* 为 VS Code 安装（v2.1.0 起写入专用 mcp.json） *)
InstallMCPServer["VSCode", "WolframLanguage"]

(* 支持的其他客户端：Cursor、Goose、Kiro 等 *)
InstallMCPServer["Cursor", "WolframLanguage"]
```

未指定 server 时，聊天类客户端（Claude Desktop、Goose）默认装通用
`Wolfram` server。

---

## 六、在数学质检流程中的用法（配合本项目）

本仓库的数学翻译质检（0801mathskill 风格）可以把 Wolfram 加入"公式验证"
环节：

1. 质检员发现可疑公式 → 摘出表达式；
2. 调用 Wolfram 工具 `WolframLanguageEvaluator` 执行：
   ```mathematica
   (* 例：验证恒等式 *)
   Integrate[1/(1+x^2)/(1+0.01 x^2), {x, 0, Infinity}]
   FullSimplify[...]   (* 化简验证 *)
   N[..., 30]          (* 高精度数值验证 *)
   ```
3. 用 Wolfram 的精确结果对照译文公式，判定是否笔误。

---

## 七、注意事项

- `WolframLanguage` 需要本机可运行 Wolfram 内核；无内核时只能用
  `WolframAlpha`（需申请免费 AppID）。
- AppID 申请：`https://developer.wolframalpha.com/portal/myapps/`
- 本地内核执行是离线的，不上传数据；`WolframAlpha` 则需联网。
- 若 MCP Market 已有 Wolfram 条目，优先用一键安装（更省事且配置由官方模板生成）。
