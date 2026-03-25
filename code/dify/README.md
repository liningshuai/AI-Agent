# Dify Workspace

这个目录用于存放你们项目里的 Dify 相关资产，而不是 Dify 本体源码。

在当前方案里，Dify 的定位是：

- 课程问答的底层编排引擎。
- 教师报告和练习生成的 Workflow / Agent 承载层。
- 自研平台工具能力的统一调用入口。
- OpenMAIC 和自研平台之间的“决策层”。

## 目录说明

```text
code/dify/
├─ apps/        # Dify App DSL、Chatflow、Workflow 示例
├─ tools/       # 提供给 Dify 的工具协议和 OpenAPI 描述
├─ prompts/     # 系统提示词和模板
└─ datasets/    # 导入 Dify 知识库的数据准备说明
```

## 当前建议维护的资产

- `apps/classroom-chatflow.example.yml`
- `apps/teacher-report-workflow.example.yml`
- `apps/exercise-agent.example.yml`
- `tools/knowledge-service.openapi.json`
- `tools/grading-service.openapi.json`
- `tools/analytics-service.openapi.json`
- `tools/exercise-service.openapi.json`
- `prompts/classroom-system.prompt.md`

## 使用约定

- 这里放“可版本化的配置资产”，不要把 Dify 的整套源码直接塞进仓库。
- Dify 作为独立服务部署，项目仓库只维护你们自己的 App、Prompt、Tool 和 Dataset 资产。
- 新增工具协议前，先和 `backend/contracts` 对齐字段，再更新这里的 OpenAPI 文件。
