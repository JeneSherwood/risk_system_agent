# 银行风控智能体系统 - 部署文档

## 项目概述

本文档详细说明如何启动银行风控智能体系统，并将其部署到 Zeabur 平台。为了满足"后端功能不依赖任何中间件"的要求，系统将采用 **无中间件 Demo 模式**，使用内存存储和模拟数据替代 Redis、PostgreSQL、Kafka 等外部依赖。

## 目录

1. [本地开发环境启动](#本地开发环境启动)
2. [无中间件 Demo 模式改造](#无中间件-demo-模式改造)
3. [Zeabur 部署步骤](#zeabur-部署步骤)
4. [前端开发与部署](#前端开发与部署)
5. [环境变量配置](#环境变量配置)
6. [验证与测试](#验证与测试)
7. [故障排查](#故障排查)

---

## 本地开发环境启动

### 前置要求

- Python 3.9+
- pip 包管理器
- Git（可选，用于版本控制）

### 安装步骤

1. **克隆项目（如果从 Git 仓库）**
```bash
git clone <repository-url>
cd risk_system_agent
```

2. **创建虚拟环境（推荐）**
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **创建必要的目录**
```bash
mkdir -p logs
mkdir -p data
```

5. **启动服务（无中间件模式）**
```bash
# 设置环境变量启用 Demo 模式
set DEMO_MODE=true  # Windows
export DEMO_MODE=true  # Linux/Mac

# 启动服务
python -m src.main
```

服务将在 `http://localhost:8000` 启动。

### 验证启动

访问以下端点验证服务是否正常运行：

- `http://localhost:8000/` - 根路径，返回系统信息
- `http://localhost:8000/health` - 健康检查
- `http://localhost:8000/docs` - Swagger API 文档

---

## 无中间件 Demo 模式改造

### 改造目标

将系统改造为不依赖任何外部中间件（Redis、PostgreSQL、Kafka）的 Demo 模式，使用：
- **内存存储**：使用 Python 字典/列表替代 Redis
- **文件存储**：使用 SQLite 或 JSON 文件替代 PostgreSQL
- **模拟数据**：使用内存队列或直接调用替代 Kafka 消息队列

### 改造清单

#### 1. 特征存储模块 (`src/feature_storage/`)

**改造内容**：
- 创建 `memory_store.py` - 内存存储实现
- 修改 `feature_store.py` - 支持内存存储模式
- 修改 `redis_client.py` - 添加内存模式回退

**实现方式**：
```python
# 使用字典存储特征数据
self._memory_store: Dict[str, Any] = {}
self._ttl_store: Dict[str, datetime] = {}
```

#### 2. 数据存储模块 (`src/data_storage/`)

**改造内容**：
- 创建 `sqlite_storage.py` - SQLite 存储实现
- 修改 `base_storage.py` - 支持 SQLite 模式
- 修改 `data_warehouse.py` - 添加 SQLite 回退

**实现方式**：
- 使用 SQLite 数据库文件（`data/risk_system.db`）
- 自动创建表结构
- 支持基本的 CRUD 操作

#### 3. 流式计算模块 (`src/streaming/`)

**改造内容**：
- 创建 `memory_queue.py` - 内存队列实现
- 修改 `kafka_client.py` - 添加内存模式回退
- 修改 `stream_processor.py` - 支持内存队列

**实现方式**：
- 使用 `queue.Queue` 或 `asyncio.Queue` 实现内存队列
- 模拟 Kafka 的发布/订阅模式
- 支持批量处理

#### 4. 配置管理

**改造内容**：
- 修改 `config/config.yaml` - 添加 Demo 模式配置
- 创建环境变量检测逻辑
- 添加模式切换机制

**配置示例**：
```yaml
# Demo 模式配置
demo_mode:
  enabled: true
  storage_type: memory  # memory | sqlite | redis
  queue_type: memory    # memory | kafka
  data_file: data/demo_data.json
```

### 改造后的架构

```
┌─────────────────────────────────────────┐
│          FastAPI 应用层                 │
├─────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌────────┐│
│  │特征服务  │  │规则引擎  │  │监控服务││
│  └────┬─────┘  └────┬─────┘  └───┬────┘│
│       │             │             │     │
│  ┌────▼─────────────▼─────────────▼────┐│
│  │      无中间件存储层 (Demo 模式)      ││
│  │  ┌──────────┐  ┌──────────┐        ││
│  │  │内存存储  │  │SQLite    │        ││
│  │  │(特征)    │  │(元数据)  │        ││
│  │  └──────────┘  └──────────┘        ││
│  │  ┌──────────┐                      ││
│  │  │内存队列  │                      ││
│  │  │(流处理)  │                      ││
│  │  └──────────┘                      ││
│  └─────────────────────────────────────┘│
└─────────────────────────────────────────┘
```

---

## Zeabur 部署步骤

### 前置准备

1. **注册 Zeabur 账户**
   - 访问 [Zeabur 官网](https://zeabur.com/)
   - 注册并登录账户

2. **准备代码仓库**
   - 将代码推送到 GitHub/GitLab 等 Git 托管平台
   - 确保仓库是公开的或已授权给 Zeabur

### 部署步骤

#### 步骤 1: 创建项目

1. 登录 Zeabur 控制台
2. 点击 "Create Project" 创建新项目
3. 选择项目名称和区域

#### 步骤 2: 部署后端服务

1. **连接代码仓库**
   - 在项目页面点击 "Deploy New Service"
   - 选择 "Deploy from GitHub"
   - 授权 Zeabur 访问您的 GitHub 账户
   - 选择 `risk_system_agent` 仓库

2. **配置构建设置**
   - Zeabur 会自动检测 Python 项目
   - 确认构建命令：`pip install -r requirements.txt`
   - 确认启动命令：`python -m src.main` 或 `uvicorn src.main:app --host 0.0.0.0 --port $PORT`

3. **设置环境变量**
   ```
   DEMO_MODE=true
   PORT=8000
   LOG_LEVEL=INFO
   ```

4. **部署服务**
   - 点击 "Deploy" 开始部署
   - 等待构建和部署完成（通常 3-5 分钟）

#### 步骤 3: 配置域名

1. 在服务页面找到 "Networking" 选项卡
2. 点击 "Generate Domain" 生成域名
3. 或绑定自定义域名（如已配置）

#### 步骤 4: 验证部署

访问生成的域名，验证服务是否正常运行：
- `https://<your-domain>.zeabur.app/` - 根路径
- `https://<your-domain>.zeabur.app/health` - 健康检查
- `https://<your-domain>.zeabur.app/docs` - API 文档

### Zeabur 配置文件

创建以下文件以优化 Zeabur 部署：

#### `Dockerfile`（可选，用于自定义构建）

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建必要目录
RUN mkdir -p logs data

# 设置环境变量
ENV DEMO_MODE=true
ENV PYTHONUNBUFFERED=1

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### `.zeabur.json`（Zeabur 配置文件）

```json
{
  "build": {
    "builder": "NIXPACKS",
    "buildCommand": "pip install -r requirements.txt"
  },
  "deploy": {
    "startCommand": "uvicorn src.main:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  },
  "env": {
    "DEMO_MODE": "true",
    "LOG_LEVEL": "INFO"
  }
}
```

#### `.dockerignore`

```
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
.venv/
venv/
env/
ENV/
*.log
logs/
data/
.git/
.gitignore
README.md
*.md
```

---

## 前端开发与部署

### 前端技术栈选择

**推荐方案：React + TypeScript + Vite**

- **React**: 主流前端框架，组件化开发
- **TypeScript**: 类型安全，提升代码质量
- **Vite**: 快速构建工具，开发体验好
- **Ant Design**: 企业级 UI 组件库，快速构建界面

### 前端功能模块

#### 1. 仪表盘（Dashboard）
- 系统概览
- 实时指标展示
- 风险事件统计
- 系统健康状态

#### 2. 数据采集管理
- 数据源配置
- 采集任务管理
- 采集历史记录
- 数据质量监控

#### 3. 特征工程
- 特征列表展示
- 特征计算
- 特征查询
- 特征存储状态

#### 4. 规则引擎
- 规则列表
- 规则创建/编辑
- 规则执行测试
- 规则执行历史

#### 5. 监控中心
- 业务指标监控
- 系统性能监控
- 告警管理
- 监控图表

#### 6. 系统设置
- 配置管理
- 用户管理（如需要）
- 日志查看

### 前端项目结构

```
frontend/
├── public/              # 静态资源
├── src/
│   ├── components/     # 公共组件
│   ├── pages/          # 页面组件
│   │   ├── Dashboard/
│   │   ├── DataCollection/
│   │   ├── FeatureEngineering/
│   │   ├── RuleEngine/
│   │   ├── Monitoring/
│   │   └── Settings/
│   ├── services/       # API 服务
│   ├── utils/          # 工具函数
│   ├── types/          # TypeScript 类型定义
│   ├── App.tsx         # 根组件
│   └── main.tsx        # 入口文件
├── package.json
├── tsconfig.json
├── vite.config.ts
└── README.md
```

### 前端部署到 Zeabur

1. **创建前端项目**
   ```bash
   npm create vite@latest frontend -- --template react-ts
   cd frontend
   npm install
   npm install antd axios
   ```

2. **配置 API 代理**
   - 开发环境：使用 Vite 代理配置
   - 生产环境：使用环境变量配置后端 API 地址

3. **构建前端**
   ```bash
   npm run build
   ```

4. **部署到 Zeabur**
   - 将前端代码推送到 Git 仓库（可与后端同仓库，不同目录）
   - 在 Zeabur 中创建新服务
   - 选择前端目录作为根目录
   - 配置构建命令：`npm install && npm run build`
   - 配置启动命令：使用静态文件服务器（如 `serve -s dist`）

---

## 环境变量配置

### 后端环境变量

| 变量名 | 说明 | 默认值 | 必需 |
|--------|------|--------|------|
| `DEMO_MODE` | 启用 Demo 模式（无中间件） | `false` | 是 |
| `PORT` | 服务端口 | `8000` | 否 |
| `LOG_LEVEL` | 日志级别 | `INFO` | 否 |
| `DATA_DIR` | 数据目录 | `./data` | 否 |
| `LOG_DIR` | 日志目录 | `./logs` | 否 |

### 前端环境变量

| 变量名 | 说明 | 默认值 | 必需 |
|--------|------|--------|------|
| `VITE_API_BASE_URL` | 后端 API 地址 | `http://localhost:8000` | 是 |
| `VITE_APP_TITLE` | 应用标题 | `银行风控智能体系统` | 否 |

### 环境变量设置方式

**本地开发**：
- 创建 `.env` 文件（后端）
- 创建 `.env.local` 文件（前端）

**Zeabur 部署**：
- 在服务设置中的 "Environment Variables" 部分添加
- 或在 `.zeabur.json` 中配置

---

## 验证与测试

### 后端 API 测试

#### 1. 健康检查
```bash
curl http://localhost:8000/health
```

预期响应：
```json
{"status": "healthy"}
```

#### 2. 系统信息
```bash
curl http://localhost:8000/
```

预期响应：
```json
{
  "name": "银行风控智能体系统",
  "version": "1.0.0",
  "status": "running",
  "phase": "阶段一：基础建设（MVP）"
}
```

#### 3. 特征服务测试
```bash
curl -X POST http://localhost:8000/api/features \
  -H "Content-Type: application/json" \
  -d '{
    "entity_id": "customer_001",
    "feature_names": ["age", "income"],
    "use_cache": true
  }'
```

#### 4. 规则引擎测试
```bash
curl -X POST http://localhost:8000/api/rules/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "customer_001",
    "transaction_amount": 10000,
    "transaction_type": "transfer"
  }'
```

### 前端功能测试

1. **页面加载测试**
   - 访问前端地址
   - 验证页面正常加载
   - 验证 API 连接正常

2. **功能模块测试**
   - 仪表盘数据展示
   - 特征查询功能
   - 规则创建和执行
   - 监控数据展示

3. **响应式测试**
   - 不同屏幕尺寸适配
   - 移动端显示效果

---

## 故障排查

### 常见问题

#### 1. 服务启动失败

**问题**：`ModuleNotFoundError: No module named 'fastapi'`

**解决方案**：
```bash
# 确保虚拟环境已激活
# 重新安装依赖
pip install -r requirements.txt
```

#### 2. 端口被占用

**问题**：`Address already in use`

**解决方案**：
- 修改 `src/main.py` 中的端口号
- 或使用环境变量 `PORT` 指定端口

#### 3. Zeabur 部署失败

**问题**：构建失败或启动失败

**解决方案**：
- 检查 `requirements.txt` 是否正确
- 确认启动命令正确
- 查看 Zeabur 构建日志
- 确保设置了 `DEMO_MODE=true` 环境变量

#### 4. 前端无法连接后端

**问题**：CORS 错误或 404 错误

**解决方案**：
- 检查后端 API 地址配置
- 在 FastAPI 中添加 CORS 中间件：
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

#### 5. Demo 模式数据丢失

**问题**：重启服务后数据丢失

**说明**：这是 Demo 模式的预期行为，数据存储在内存中，重启后会丢失。

**解决方案**：
- 如需持久化，启用 SQLite 存储模式
- 或定期导出数据到 JSON 文件

---

## 后续优化建议

### 1. 数据持久化
- 使用 SQLite 替代内存存储
- 定期备份数据
- 实现数据导入/导出功能

### 2. 性能优化
- 添加缓存机制
- 优化数据库查询
- 实现异步处理

### 3. 安全性增强
- 添加身份认证
- 实现 API 密钥管理
- 添加请求限流

### 4. 监控与日志
- 集成日志收集服务
- 添加性能监控
- 实现告警通知

---

## 附录

### A. API 端点列表

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/` | 系统信息 |
| GET | `/health` | 健康检查 |
| GET | `/docs` | API 文档 |
| POST | `/api/features` | 获取特征 |
| POST | `/api/rules/evaluate` | 规则评估 |
| GET | `/api/monitoring/business` | 业务指标 |
| GET | `/api/monitoring/system` | 系统指标 |

### B. 相关文档

- [阶段一实施计划](./阶段一实施计划.md)
- [银行风控智能体应用详细设计](../银行风控智能体应用详细设计.md)
- [使用示例](../docs/使用示例.md)

### C. 联系方式

如有问题，请参考：
- 项目 README.md
- Zeabur 官方文档：https://zeabur.com/docs

---

**文档版本**: v1.0  
**最后更新**: 2025-01-XX  
**维护者**: 开发团队

