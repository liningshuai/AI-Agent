# 基于 Dify + OpenMAIC 的参赛平台架构设计

## 1. 架构定位

本方案采用“Dify 编排 + OpenMAIC 呈现 + 自研平台闭环”的思路。

- 你们真正交付给评委的，不是单个课程机器人，而是一套支持跨课程快速构建、部署和嵌入的教育 AI 平台。
- `Dify` 在本方案中的定位是底层编排引擎，负责 Agent、Chatflow、Workflow、知识库绑定和工具调用。
- `OpenMAIC` 在本方案中的定位是互动课堂运行时，负责多角色课堂、白板、场景渲染、课堂互动体验。
- `自研平台` 在本方案中的定位是教育业务主系统，负责课程管理、作业批改、知识中间件、学情分析、练习闭环和平台适配。

一句话定义：

> Dify 负责“怎么编排与决策”，OpenMAIC 负责“怎么把课堂呈现出来”，自研平台负责“怎么让教育业务真正跑起来并形成闭环”。

---

## 2. 总体架构图

```mermaid
flowchart TD
    Teacher[教师]
    Student[学生]
    Admin[管理员]

    Chaoxing[超星 / 模拟超星]
    DingTalk[钉钉 / 模拟钉钉]

    AdminWeb[教师后台]
    Widget[学生嵌入式组件<br/>H5 Widget / iframe / JS SDK]
    OpenMAIC[OpenMAIC 互动课堂运行时]

    Gateway[API Gateway / BFF]
    Adapter[Platform Adapter Service]
    IAM[IAM / 课程上下文]

    Studio[Agent Studio Service]
    Runtime[Agent Runtime Service]
    Knowledge[Knowledge Service]
    Assignment[Assignment Service]
    Parser[Document Parser Service]
    Grading[Grading Service]
    Analytics[Analytics Service]
    Exercise[Exercise Service]
    Classroom[Classroom Bridge Service]
    Notify[Notification Service]

    Dify[Dify Orchestrator<br/>Agent / Chatflow / Workflow]
    DifyAssets[code/dify<br/>apps / tools / prompts / datasets]

    PG[(PostgreSQL + pgvector)]
    Redis[(Redis)]
    MQ[(RabbitMQ)]
    MinIO[(MinIO)]
    LLM[LLM Provider Layer]

    Teacher --> AdminWeb
    Admin --> AdminWeb
    Student --> Chaoxing
    Student --> DingTalk
    Chaoxing --> Adapter
    DingTalk --> Adapter
    Adapter --> Gateway
    Student --> Widget
    Widget --> Gateway
    AdminWeb --> Gateway

    Widget --> OpenMAIC
    OpenMAIC --> Classroom

    Gateway --> IAM
    Gateway --> Studio
    Gateway --> Assignment
    Gateway --> Analytics
    Gateway --> Exercise
    Gateway --> Classroom

    Studio --> Knowledge
    Studio --> DifyAssets
    Studio --> PG

    Classroom --> Dify
    Dify --> DifyAssets
    Dify --> Knowledge
    Dify --> Grading
    Dify --> Analytics
    Dify --> Exercise

    Runtime --> LLM
    Runtime --> Redis
    Runtime --> PG

    Knowledge --> PG
    Knowledge --> MinIO

    Assignment --> MinIO
    Assignment --> PG
    Assignment --> MQ

    MQ --> Parser
    Parser --> MinIO
    Parser --> PG
    Parser --> MQ

    MQ --> Grading
    Grading --> Runtime
    Grading --> Knowledge
    Grading --> PG
    Grading --> MQ

    MQ --> Analytics
    Analytics --> PG
    Analytics --> Redis
    Analytics --> MQ

    Exercise --> Runtime
    Exercise --> Knowledge
    Exercise --> PG
    Exercise --> MQ

    MQ --> Notify
    Notify --> Widget
    Notify --> AdminWeb
```

### 图中最关键的边界

- `OpenMAIC` 不再承担 LangGraph 深度编排职责，而是聚焦课堂运行时和互动呈现。
- `Classroom Bridge Service` 是 OpenMAIC 和 Dify 之间的正式桥接层，负责协议转换、上下文注入、动作映射。
- `Dify` 不直接替代你们的教育业务服务，它调用的工具仍然是你们自研的 `knowledge / grading / analytics / exercise`。
- `Agent Runtime Service` 不再是课堂总编排器，而是底层模型能力适配层，供 `grading`、`exercise` 或 Dify 工具链调用。
- `Grading + Analytics + Exercise` 仍然是评委最看重的“测-评-练”闭环核心。

---

## 3. 服务拆分与职责

| 服务 / 目录 | 核心职责 | 和 Dify / OpenMAIC 的关系 | 比赛优先级 |
| --- | --- | --- | --- |
| `platform-adapter-service` | 模拟超星/钉钉接入，处理 launch 上下文、课程映射、签名校验 | 自研，承接平台嵌入入口 | 高 |
| `api-gateway` | 统一入口、鉴权、接口聚合、限流 | 自研，汇总所有后端能力 | 高 |
| `agent-studio-service` | 课程 Agent 模板、Prompt、工具开关、Rubric、Dify 绑定 | 管理 Dify App 绑定信息和本地课程配置 | 高 |
| `agent-runtime-service` | 统一模型调用、结构化输出、Provider 适配 | 作为内部模型能力层，被 Dify 工具或业务服务调用 | 中高 |
| `knowledge-service` | 课程知识点树、跨课程能力标签、知识检索、知识映射 | 既服务教师后台，也作为 Dify 工具被调用 | 高 |
| `assignment-service` | 作业发布、提交、附件管理、任务触发 | 自研主链服务 | 高 |
| `document-parser-service` | `docx/pdf/txt/java` 解析，生成段落/代码行/表格锚点 | 自研，可借鉴 OpenMAIC 文档处理思路 | 高 |
| `grading-service` | 精细批改、批注定位、评分、错误分类 | 自研主引擎，可作为 Dify 工具提供摘要或报告输入 | 最高 |
| `analytics-service` | 学情画像、风险预警、班级共性错误分析 | 自研主引擎，可被 Dify 教师报告流程调用 | 最高 |
| `exercise-service` | 题库检索优先、生成兜底、个性化练习推荐 | 自研主引擎，也可被 Dify 练习 Agent 调用 | 高 |
| `classroom-service` | OpenMAIC 桥接、课堂上下文注入、Dify 调度、动作映射 | 直接承担“OpenMAIC -> Dify -> Classroom Action”链路 | 高 |
| `notification-service` | 批改完成、预警提醒、练习推荐通知 | 自研辅助服务 | 中 |
| `code/dify/` | Dify App DSL、工具协议、Prompt、Dataset 资产 | 不属于业务后端服务，但属于编排层核心资产 | 高 |
| `code/OpenMAIC-main/` | 互动课堂运行时、前端界面、白板、场景渲染 | 作为展示层保留和改造 | 高 |

---

## 4. Dify、OpenMAIC、自研平台的准确分工

### 4.1 Dify 负责什么

- 课堂问答的决策编排。
- 多工具调用顺序控制。
- 教师报告 Workflow。
- 个性化练习 Agent / Chatflow。
- 课程知识库绑定与变量注入。

### 4.2 OpenMAIC 负责什么

- 课堂角色化展示。
- 多轮课堂对话的前端呈现。
- 白板、幻灯片、Quiz、PBL 场景渲染。
- 课堂动作执行和播放状态机。

### 4.3 自研平台必须负责什么

- 用户、课程、班级、角色和嵌入上下文。
- 作业提交、文档解析、精细批注和评分。
- 知识中间件和跨课程能力层。
- 学情分析、风险预警、教师报告数据源。
- 增量练习推荐与练习结果回流。
- 超星/钉钉接入与前后端主系统。

### 4.4 OpenMAIC 模块映射建议

| OpenMAIC 模块 | 你们系统中的用途 | 建议处理方式 |
| --- | --- | --- |
| `lib/orchestration/` | 原多智能体编排逻辑 | 弱化或替换，不再作为主编排层，改由 `classroom + Dify` 负责 |
| `components/scene-renderers/` | 幻灯片、Quiz、PBL、互动场景渲染 | 重点复用 |
| `app/api/chat/` | 课堂问答入口参考 | 改造为调用 `backend/classroom` |
| `lib/playback/` | 课堂播放状态机 | 保留并适配新动作协议 |
| `lib/action/` | 白板和课堂动作执行 | 保留并适配新动作协议 |
| `lib/pdf/` / `app/api/parse-pdf/` | 文档解析思路 | 可借鉴，但正式作业批注仍放自研 `document-parser-service` |
| `app/api/quiz-grade/` | 课堂轻量 Quiz 评分 | 仅保留为课堂增强功能，不替代正式作业批改 |

### 4.5 Dify 资产目录映射建议

| 目录 | 用途 | 负责人 |
| --- | --- | --- |
| `code/dify/apps/` | 课程 Chatflow、教师报告 Workflow、练习 Agent DSL | 成员2 |
| `code/dify/tools/` | `knowledge / grading / analytics / exercise` 的 OpenAPI 协议 | 成员2 主导，成员3/4协作 |
| `code/dify/prompts/` | 课程系统提示词、教师报告模板、练习生成模板 | 成员2 |
| `code/dify/datasets/` | 导入 Dify 的知识库原始材料和清洗说明 | 成员2 协调，课程资料可多人协作 |

---

## 5. 核心业务链路图

### 5.1 课程 Agent 配置与课堂启动

```mermaid
sequenceDiagram
    participant T as 教师
    participant W as 教师后台
    participant G as API Gateway
    participant S as Agent Studio
    participant K as Knowledge Service
    participant P as PostgreSQL/MinIO
    participant D as Dify
    participant A as 平台适配服务
    participant SW as 学生嵌入组件
    participant O as OpenMAIC
    participant C as Classroom Bridge

    T->>W: 配置课程 Agent / 上传课程资料 / 设置 Rubric
    W->>G: 保存课程配置
    G->>S: 创建或更新课程 Agent
    S->>K: 建立课程知识空间与跨课程能力标签
    K->>P: 保存知识点树 / 资源 / 检索索引
    S->>D: 绑定 Dify App、工具协议和变量
    S->>P: 保存课程 Agent 与 Dify 绑定信息

    A->>G: 传入超星/钉钉上下文
    G->>SW: 返回课程与用户上下文
    SW->>O: 打开互动课堂页
    O->>C: 发起课堂问答或讲解请求
    C->>D: 调用课程 Chatflow / Agent
    D->>K: 调用知识工具检索课程内容
    D-->>C: 返回结构化课堂动作和讲解内容
    C-->>O: 映射成 OpenMAIC 可执行动作
    O-->>SW: 渲染课堂对话、白板和场景内容
```

### 5.2 作业批改与定位批注闭环

```mermaid
sequenceDiagram
    participant S as 学生
    participant SW as 学生嵌入组件
    participant G as API Gateway
    participant AS as Assignment Service
    participant M as MinIO
    participant MQ as RabbitMQ
    participant DP as Document Parser
    participant GS as Grading Service
    participant KS as Knowledge Service
    participant RT as Agent Runtime
    participant AN as Analytics Service

    S->>SW: 上传作业 / 实验报告 / 代码
    SW->>G: 提交作业
    G->>AS: 创建提交记录
    AS->>M: 保存原始文件
    AS->>MQ: 发布 assignment.submitted

    MQ->>DP: 触发文档解析
    DP->>M: 读取原始文件
    DP->>AS: 回写锚点结果
    DP->>MQ: 发布 document.parsed

    MQ->>GS: 触发精细批改
    GS->>KS: 获取 Rubric、知识点和标准要点
    GS->>RT: 调用模型生成批语、原因解释和修改建议
    GS->>AS: 保存分数、总评、逐条批注
    GS->>MQ: 发布 grading.completed

    MQ->>AN: 更新掌握度、薄弱点和风险分
    SW->>AS: 查询批改结果
    AS-->>SW: 返回定位批注和改进建议
```

### 5.3 学情分析、教师报告与增量练习闭环

```mermaid
sequenceDiagram
    participant W as 教师后台
    participant AN as Analytics Service
    participant D as Dify
    participant KS as Knowledge Service
    participant EX as Exercise Service
    participant SW as 学生嵌入组件
    participant ST as 学生

    AN->>AN: 汇总问答、作业、练习事件
    AN->>AN: 计算掌握度、跨课程能力画像、风险等级

    W->>AN: 请求班级分析报告
    AN->>D: 调用教师报告 Workflow
    D->>KS: 获取知识薄弱点与课程上下文
    D-->>AN: 返回结构化教师报告草稿
    AN-->>W: 展示班级共性错误与干预建议

    AN->>D: 触发个性化练习 Agent
    D->>EX: 调用题库检索 / 练习生成工具
    EX-->>D: 返回练习题、答案、解析、推荐原因
    D-->>SW: 返回个性化增量练习

    ST->>SW: 完成练习
    SW->>AN: 回传练习结果
    AN->>AN: 更新画像与风险等级
```

---

## 6. 数据与中间件设计

### 6.1 推荐中间件

- `PostgreSQL + pgvector`：主业务库和向量检索。
- `Redis`：缓存、限流、会话、异步状态。
- `RabbitMQ`：异步事件总线。
- `MinIO`：原始作业、解析中间产物、报告导出文件。
- `Dify`：独立部署的编排引擎，通过 API 与你们平台交互。

### 6.2 建议最先落地的核心表

- `users`
- `courses`
- `agent_instances`
- `knowledge_nodes`
- `resource_chunks`
- `assignments`
- `submissions`
- `grading_tasks`
- `annotations`
- `learning_events`
- `student_knowledge_mastery`
- `practice_sets`

### 6.3 关键事件主题

- `assignment.submitted`
- `document.parsed`
- `grading.completed`
- `analytics.updated`
- `exercise.generated`
- `risk.alert.created`

---

## 7. 演示版物理部署图

逻辑上按微服务设计，物理上为了 5 人团队可控，建议收敛为 7 个应用。

```mermaid
flowchart LR
    FE1[teacher-admin-web]
    FE2[student-widget-web]
    APP1[app-gateway<br/>gateway + adapter + iam]
    APP2[app-core<br/>agent-studio + knowledge + runtime]
    APP3[app-grading<br/>assignment + parser + grading]
    APP4[app-analytics<br/>analytics + exercise + notification]
    APP5[app-classroom-bridge<br/>classroom]
    APP6[app-openmaic<br/>interactive classroom runtime]
    APP7[dify-orchestrator]

    PG[(PostgreSQL + pgvector)]
    Redis[(Redis)]
    MQ[(RabbitMQ)]
    MinIO[(MinIO)]

    FE1 --> APP1
    FE2 --> APP1
    FE2 --> APP6

    APP1 --> APP2
    APP1 --> APP3
    APP1 --> APP4
    APP1 --> APP5

    APP6 --> APP5
    APP5 --> APP7

    APP7 --> APP2
    APP7 --> APP3
    APP7 --> APP4

    APP2 --> PG
    APP2 --> Redis
    APP2 --> MinIO

    APP3 --> PG
    APP3 --> MQ
    APP3 --> MinIO

    APP4 --> PG
    APP4 --> MQ
    APP4 --> Redis

    APP5 --> Redis
    APP6 --> Redis
    APP7 --> Redis
```

### 部署建议

- 演示版使用 `Docker Compose` 足够。
- 答辩材料中额外提供一张 `K8s-ready` 架构图即可。
- 500 并发的表述重点放在网关限流、任务异步化、静态资源分离、OpenMAIC 与编排分层、重任务排队处理。

---

## 8. 按实现顺序的开发路线

### 第一阶段：先跑通新主链

- 明确 `code/dify/apps`、`code/dify/tools` 的目录和命名规范。
- 打通 `OpenMAIC -> classroom -> Dify` 课堂链路。
- 打通 `assignment -> parser -> grading -> annotation view` 批改链路。
- 在教师后台保留最小可用的课程 Agent 配置页。

### 第二阶段：做出比赛亮点

- 做课程知识点树和跨课程能力层。
- 做定位批注、错误类型归因和可回溯评分。
- 做学情画像、风险预警和班级共性错误报告。
- 做增量练习检索优先、生成兜底。

### 第三阶段：补足平台感

- 做超星/钉钉模拟接入页。
- 做教师学情看板和练习下发页。
- 做 Dify 教师报告 Workflow 演示。
- 做一键演示脚本、录屏脚本和答辩台词。

---

## 9. 比赛汇报时的讲法

建议把你们的作品定义为：

> 一个以 Dify 作为底层编排引擎、以 OpenMAIC 作为互动课堂展示层、以自研教育业务平台作为核心闭环的可嵌入式跨课程 AI Agent 通用架构平台。

答辩时重点强调：

- 我们不是简单套壳 OpenMAIC，而是把它定位为课堂运行时。
- 我们也不是把 Dify 直接当成作品本身，而是把它作为可替换的底层编排引擎。
- 真正的创新在于跨课程知识中间件、精细化批改、学情闭环、增量练习和平台适配层。
- 这套架构既能做 Demo，也具备工程化扩展空间。

---

## 10. 最小可交付版本定义

如果时间有限，最低要完成下面这条闭环：

1. 教师创建课程 Agent，并为课程绑定 Dify App 和知识资料。
2. 学生从模拟超星或钉钉进入嵌入式组件。
3. 学生使用 OpenMAIC 互动课堂进行课程问答，实际编排由 Dify 驱动。
4. 学生上传作业或实验报告。
5. 系统返回带定位批注的批改结果。
6. 系统生成学生学情画像和班级共性错误摘要。
7. 系统推荐或生成一组增量练习。

这条链路一旦跑通，你们的作品就已经很接近比赛高分答案。
