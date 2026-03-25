# 服务双创大赛项目协作说明

本目录用于组织第十七届中国大学生服务外包创新创业大赛项目资料、代码和方案文档。

当前项目目标是围绕赛题“可嵌入式跨课程 AI Agent 通用架构平台”，采用“Dify 编排 + OpenMAIC 呈现 + 自研平台闭环”的方案，构建一个面向高校课程场景的跨课程教学智能平台。

## 目录结构

```text
服务双创大赛/
├─ code/                         # 所有代码统一放在这里
│  ├─ dify/                      # Dify 配置资产和工具协议
│  ├─ backend/                   # Python 后端，使用 uv 管理
│  ├─ OpenMAIC-main/             # OpenMAIC 主代码，用于课堂互动能力
│  └─ .tmp_openmaic/             # 临时研究克隆，默认不纳入协作主线
├─ docs/                         # 架构设计、方案文档、接口草案
├─ 作业、实验报告批改案例/        # 比赛样例和批改分析材料
├─ 01-...参赛手册.pdf
├─ 03-...A类赛题手册.pdf
└─ README.md
```

## 当前代码分工建议

五人小组建议按模块拆分，尽量减少相互阻塞。

1. `平台接入与网关`
   负责 `code/backend` 中 `gateway`、`platform_adapter`，以及超星/钉钉模拟接入。
2. `Dify 编排、Agent 与知识中间件`
   负责 `code/dify`、`agent_studio`、`agent_runtime`、`knowledge`，包括 Dify 应用编排、课程知识点树和跨课程能力标签。
3. `作业解析与批改`
   负责 `assignment`、`grading`，后续补 `document parser`、批注定位和规则引擎。
4. `学情分析与练习闭环`
   负责 `analytics`、`exercise`，实现画像、预警、推荐练习。
5. `互动课堂与前端集成`
   负责 `OpenMAIC-main`、嵌入式组件、教师后台，以及 OpenMAIC、Dify 和后端桥接。

## 开发主线

### 1. 后端骨架

位置：[code/backend](./code/backend)

使用 `uv` 管理，当前已经初始化完成。

常用命令：

```powershell
cd code/backend
uv sync --python 3.12 --extra dev
uv run pytest
uv run ruff check .
uv run python -m uvicorn edu_agent_platform.services.gateway.main:app --reload --port 8000
```

根目录也提供了便于协作的启动入口：

```powershell
make backend-check
make backend-gateway
make infra-up
```

如果本机没有 `make`，可以直接使用 `scripts/` 下的 PowerShell 脚本。

### 2. OpenMAIC

位置：[code/OpenMAIC-main](./code/OpenMAIC-main)

这是你们互动课堂和多智能体演示能力的基础代码，不建议直接把它当整个平台后端，而是作为课堂运行时和渲染引擎使用。

### 3. Dify

位置：[code/dify](./code/dify)

这里不是 Dify 本体源码，而是你们项目里和 Dify 相关的配置资产目录，用来维护：

- Agent / Chatflow / Workflow 导出文件
- 提示词模板
- 工具定义
- 知识库导入说明

### 4. 架构文档

位置：[docs/基于OpenMAIC的参赛平台架构设计.md](./docs/基于OpenMAIC的参赛平台架构设计.md)

这份文档是当前开发和答辩的总参考，请优先按它的服务边界推进。

### 5. 协作脚本与模板

- 根目录启动脚本：[`scripts/`](./scripts)
- 代码工作区说明：[code/README.md](./code/README.md)
- 团队任务看板模板：[docs/团队任务看板模板.md](./docs/团队任务看板模板.md)
- 五人详细分工：[docs/五人详细分工与代码所有权.md](./docs/五人详细分工与代码所有权.md)

## 团队协作建议

### 分支命名

推荐：

- `feature/backend-gateway`
- `feature/grading-engine`
- `feature/openmaic-bridge`
- `docs/ppt-outline`
- `fix/api-contract`

### 提交范围

- 一个提交尽量只做一类事情，不要把“文档、后端、前端、样例数据”混在同一提交里。
- 涉及公共接口改动时，先更新 `docs/`，再改代码。
- 涉及跨组协作的字段和接口，优先约定契约模型，再分别实现。

### 协作原则

- 代码统一放在 `code/` 下，不要把新代码直接散落到根目录。
- 比赛资料、截图、PDF、答辩材料统一保留在根目录或 `docs/`。
- 临时实验代码放各自分支，不要直接堆进主线。
- `code/.tmp_openmaic` 是临时分析目录，默认不作为正式协作对象。

## 接下来优先级

建议团队先按下面顺序推进：

1. 明确数据库表结构和接口契约。
2. 明确 Dify 中的课堂编排 App、知识库与工具协议。
3. 打通 `作业上传 -> 解析 -> 批改 -> 批注返回` 主链路。
4. 打通 `学情画像 -> 薄弱点识别 -> 练习推荐` 闭环。
5. 将 OpenMAIC 接入学生端“课程问答/互动课堂”页，并通过 `classroom` 服务调用 Dify。
6. 补教师后台和模拟超星/钉钉嵌入页。

## 说明

- 根目录主要放“项目资料”和“协作文档”。
- `code/` 目录主要放“可运行代码”。
- 如果后面要初始化 Git 仓库，建议就在当前根目录执行，这样 `docs/` 和 `code/` 可以一起协作管理。
