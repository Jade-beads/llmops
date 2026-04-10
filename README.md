# llmops-api

一个面向 LLM 应用的 Python API 项目基础骨架，当前采用按功能分层的目录结构，便于后续扩展 Flask、数据库、模型调用、中间件和路由模块。

## 项目目录

```text
llmops-api/
├── app/                            # 应用入口集合
│   ├── __init__.py
│   └── http/
├── config/                         # 应用配置文件
│   ├── __init__.py
│   ├── config.py
│   └── default_config.py
├── internal/                       # 应用内部实现目录
│   ├── core/                       # LLM 核心能力目录
│   │   ├── agent/
│   │   ├── chain/
│   │   ├── model_runtime/
│   │   ├── moderation/
│   │   ├── prompt/
│   │   ├── tool/
│   │   └── vector_store/
│   ├── exception/                  # 通用异常目录
│   │   ├── __init__.py
│   │   └── exception.py
│   ├── extension/                  # Flask 扩展目录
│   │   ├── __init__.py
│   │   └── database_extension.py
│   ├── handler/                    # 路由处理器、控制器目录
│   │   ├── __init__.py
│   │   └── account_handler.py
│   ├── middleware/                 # 应用中间件目录
│   │   ├── __init__.py
│   │   └── middleware.py
│   ├── migration/                  # 数据库迁移目录
│   │   └── versions/
│   ├── model/                      # 数据模型目录
│   │   ├── __init__.py
│   │   └── account.py
│   ├── router/                     # 应用路由目录
│   │   ├── __init__.py
│   │   └── router.py
│   ├── schedule/                   # 调度任务目录
│   │   └── __init__.py
│   ├── schema/                     # 请求和响应结构体目录
│   │   └── __init__.py
│   ├── server/                     # 应用构建目录
│   │   └── __init__.py
│   ├── service/                    # 服务层目录
│   │   ├── __init__.py
│   │   └── oauth_service.py
│   └── task/                       # 任务目录
│       └── __init__.py
├── pkg/                            # 扩展包目录
│   ├── __init__.py
│   └── oauth/
│       ├── __init__.py
│       └── github_oauth.py
├── storage/                        # 本地存储目录
├── test/                           # 测试目录
├── .env                            # 环境变量配置
├── .gitignore                      # Git 忽略文件
├── requirements.txt                # Python 依赖清单
└── README.md                       # 项目说明文件
```

## 目录说明

### `app/`

应用入口相关目录，用于组织启动逻辑、HTTP 服务初始化等内容。

### `config/`

项目配置目录：

- `config.py`：运行时配置。
- `default_config.py`：默认配置项。

### `internal/core/`

LLM 核心能力目录，用于承载与模型能力直接相关的实现：

- `agent/`：Agent 相关逻辑。
- `chain/`：链式调用或工作流逻辑。
- `model_runtime/`：模型运行时与调用封装。
- `moderation/`：内容审核相关能力。
- `prompt/`：Prompt 模板与管理。
- `tool/`：工具调用逻辑。
- `vector_store/`：向量库相关逻辑。

### `internal/exception/`

通用异常定义目录，统一维护项目中的自定义异常。

### `internal/extension/`

Flask 扩展初始化目录，例如数据库、缓存、日志等扩展都可以放在这里统一管理。

### `internal/handler/`

控制器目录，主要负责接收请求、调用服务并返回响应。

### `internal/middleware/`

中间件目录，可用于处理鉴权、登录校验、请求预处理、响应后处理等公共逻辑。

### `internal/migration/`

数据库迁移目录，通常由迁移工具自动生成和维护。

### `internal/model/`

数据库模型目录，定义 ORM 模型。

### `internal/router/`

路由注册目录，用于统一组织蓝图、接口路径和路由映射。

### `internal/schedule/`

调度任务目录，可用于放置定时任务、周期任务相关实现。

### `internal/schema/`

请求和响应数据结构目录，适合定义参数校验、序列化和反序列化对象。

### `internal/server/`

应用构建目录，用于组织 Flask 应用创建、注册扩展、注册路由等初始化逻辑。

### `internal/service/`

服务层目录，封装具体业务逻辑，供 `handler` 或其他模块调用。

### `internal/task/`

任务目录，用于放置即时任务、延迟任务或异步任务相关代码。

### `pkg/`

扩展包目录，用于存放与业务相对独立的辅助包或第三方能力封装，例如 OAuth 集成。

### `storage/`

本地存储目录，可用于保存上传文件、临时文件或本地缓存数据。

### `test/`

测试目录，用于放置单元测试、集成测试等测试代码。

## 环境准备

创建并激活虚拟环境后安装依赖：

```powershell
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
```

如果 PowerShell 阻止脚本执行，可先临时运行：

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```
