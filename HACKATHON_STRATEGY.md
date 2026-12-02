# 主线 3：2026-12 ~ 2027-01 全球高奖池 AI 黑客松实战战略书

> **策略结论**：主线 1（Raenest $13K USDC 动画，12/13 截止）负责 **2 周内最快拿钱**；主线 3 瞄准 **万美元级现金 + 达沃斯/大厂履历背书**，按**外部依赖阻力由低到高**排定三场真实在窗赛事的执行顺序：

| 优先级 | 赛事名称 | 现金奖池 | 截止时间 | 为什么适合你 & 核心技术要求 | 当前推进状态 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **P0 首攻** | **Open Agentic Web Challenge**<br>*(Cognizant · Mozilla · MIT NANDA · AWS)* | **$10,000**<br>（一等奖 $5K + 二等奖 $3K + 三等奖 $2K + Mozilla Otari Credits + 达沃斯 Davos 宣传曝光） | **2027-01-11** | **零外部平台审核阻塞！** 纯开源 Web 标准（`agent-manifest.json` + 便携式 Neuro SAN JSON/HOCON 多 Agent 网络 + 浏览器内 Runtime + 跨站 `peer-link` + `sly_data` 隐私边界 + 2 分钟 YouTube Demo）。**Design 占 25% 均权**，你用 Apple × `1mage.ai` 高定产品体验直接碾压全网工程师丑陋聊天框。 | **已在本目录搭建完成可运行原型 `StudioMesh`**，部署 GitHub Pages/Vercel 即可公开运行！ |
| **P1 并行** | **Cloud9 × JetBrains「Sky's The Limit 2026」** | **$25,000** | **2027-01-12** | 避开需要等 GRID 赛事 API 审批的数据赛道，直接切入 **Category 3: Event Mini Game（粉丝互动小游戏）+ Bonus: Best AI-Powered Workflow Story**。只需使用 JetBrains IDE（WebStorm/Rider 或免费版/试用版）+ 你刚打磨的顶级 Web3D/INKS. 级美术小游戏管线 + 2–3 分钟 Demo 视频。 | 待主线 1 交单后（12/14 起）用 4 天出高美学 Cloud9 互动游戏成品 |
| **P2 冲刺** | **Codegeist 2026（Atlassian）** | **$120,000**<br>（三赛道各 $15K/$8K/$5K + Rovo/MCP 单项奖各 $1.5K） | **2026-12-22** | 必须运行在 **Atlassian Forge** 上并集成 Jira/Confluence/Rovo/MCP，且需提交可供评委安装的真实 Forge 安装链接。建议选题：**Apps for Business Teams — Creative Asset & Brand Brief Context Auditor（Rovo Agent + `rovo:mcp`）**，一箭三雕同时角逐主赛道 + Best Rovo Agent + Best MCP App。 | 需你先用免费 Atlassian Cloud 开发者账号完成 `forge login`（5 分钟）后立刻部署 |

---

## P0 冠军选题：`StudioMesh` — Open Agentic Creative Production Web

### 为什么这个选题极易冲进 Open Agentic Web Challenge 前三？
1. **100% 命中官方 MVP Profile 0.3 五大强制规范**：
   - `agent-manifest.json`：公开可读、标准声明双网络入口与 CORS 元数据；
   - `networks/creative-director.json`（Site A，便携式 Neuro SAN 数据模型）：包含 `front_agent` + 4 个专职子 Agent（Brief Decoder、Storyboard Architect、Visual Lookdev Director、Compliance Auditor）；
   - `networks/production-pricing-peer.json`（Site B，跨源 Peer Agent Network）：演示 **Consent Gate（用户显式点击批准跨站加载）** 后，在浏览器内加载外部制片报价与多模型参数转译（Higgsfield / Seedance / Kling）网络；
   - **Live `sly_data` Trust Firewall Inspector**：把规范里最抽象也最加分的“私有上下文（`sly_data`）跨站默认拒绝（Deny-by-Default）、仅放行显式白名单字段”做成可视化实时防火墙监视台（比如客户的保密预算上限 `client_budget_cap` 和 `api_token` 被自动拦截，仅放行 `deliverable_specs`）；
   - **Pluggable Inference（零门槛双模式）**：评委打开链接**不填 API Key 就能在 Built-in Deterministic Sandbox 下跑完真实多 Agent 协作与跨站授权全流程**，同时右上角支持一键切换 **BYOK（OpenAI / Otari / OpenRouter / Gemini 兼容端点直连浏览器推理）**！
2. **Design 维度（25% 权重）直接拉满**：采用 `Apple × 1mage.ai` 光学画廊级双栏架构——左栏对话与跨站授权、右栏实时多 Agent 拓扑图 + `sly_data` 隐私审计面板 + 可导出的分镜/排产 JSON 与制片单。
