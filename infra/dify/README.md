# Dify Self-Hosted Runtime

这个目录用于放置你们项目自己的 Dify 部署配置，而不是 Dify 编排资产本身。

目录分工：

- `code/dify/`：你们自己维护的 Dify App、Tools、Prompts、Datasets 资产。
- `infra/dify/`：Dify 运行环境、部署说明、本地环境变量模板和启动脚本入口。

## 当前部署策略

- 使用 Dify 官方 Docker Compose 自托管方案。
- 官方源码放在 `infra/dify/source/`，该目录默认不纳入 Git。
- 本地环境变量放在 `infra/dify/.env`，也默认不纳入 Git。

## 默认本地访问地址

- Dify 控制台：`http://127.0.0.1:8088`
- Dify API 基址：`http://127.0.0.1:8088/v1`

## 默认初始化口令

- 管理员初始化密码：`Admin@20260326`

首次进入时，如果 Dify 提示你创建初始管理员，就使用上面的密码。

## 常用命令

```powershell
make dify-up
make dify-ps
make dify-down
```

如果本机没有 `make`，也可以直接运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\dify-up.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\dify-ps.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\dify-down.ps1
```

## 和你们项目的关系

你们当前后端默认会把 Dify 当成编排层，目标地址是：

- `DIFY_BASE_URL=http://127.0.0.1:8088/v1`

部署完成后，后端的 `classroom` 服务就可以往这个地址发起编排请求。
