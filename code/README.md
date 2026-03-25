# Code Workspace

本目录专门用于存放项目代码，避免和比赛材料、方案文档、样例数据混在一起。

## 目录说明

```text
code/
├─ dify/               # Dify 配置资产，不存放 Dify 本体源码
├─ backend/            # Python 后端工作区，使用 uv 管理
├─ OpenMAIC-main/      # OpenMAIC 主代码，负责互动课堂能力
└─ .tmp_openmaic/      # 临时研究克隆，不建议直接在这里开发
```

## 推荐开发边界

### `dify/`

这里存放 Dify 相关资产：

- Agent / Chatflow / Workflow 导出文件
- 工具定义和 OpenAPI 协议
- 提示词模板
- 课程知识库导入说明

推荐在这里维护：

- `apps/`
- `tools/`
- `prompts/`
- `datasets/`

### `backend/`

这里承载你们自研的平台核心能力：

- `gateway`
- `platform_adapter`
- `agent_studio`
- `agent_runtime`
- `knowledge`
- `assignment`
- `grading`
- `analytics`
- `exercise`
- `classroom`

推荐在这里实现：

- 统一 Agent 开发与部署能力
- 知识中间件
- 作业批改与定位批注
- 学情分析与增量练习
- OpenMAIC 桥接接口
- Dify 编排桥接接口

### `OpenMAIC-main/`

这里承载互动课堂能力：

- 多智能体课堂演示
- 幻灯片 / Quiz / PBL 场景
- 白板与语音互动

推荐在这里实现：

- 学生侧“互动课堂”页
- 与后端 `classroom` 服务的集成
- 嵌入式组件 UI 的 OpenMAIC 接入
- 保留播放、动作执行、白板和场景渲染能力

### `.tmp_openmaic/`

仅用于查阅上游实现，不建议团队把正式开发提交放在这里。

## 常用命令

### 后端

```powershell
cd code/backend
uv sync --python 3.12 --extra dev
uv run pytest
uv run ruff check .
uv run python -m uvicorn edu_agent_platform.services.gateway.main:app --reload --port 8000
```

### OpenMAIC

```powershell
cd code/OpenMAIC-main
pnpm install
pnpm dev
```

## 协作建议

- 不要在 `code/` 根目录直接散落新文件，尽量放到对应子项目中。
- 后端接口和数据结构改动，优先同步到 `docs/`。
- 与 OpenMAIC 相关的改造，尽量通过桥接层接入，不要把平台逻辑直接塞进 OpenMAIC 核心目录。
- 与 Dify 相关的流程配置、应用 DSL 和工具协议，尽量统一存放在 `code/dify/`。
- Dify 负责编排，OpenMAIC 负责课堂呈现，自研 backend 负责教育业务闭环。
- 如果某个成员做实验性尝试，优先开单独分支，不要直接改团队主线。
