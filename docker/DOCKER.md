# Docker 镜像构建与部署指南

## 项目结构

本项目使用多阶段构建 Docker 镜像，包含：
- **前端**：React + TypeScript + Vite
- **后端**：Python + FastAPI

## 快速开始

### 1. 构建镜像

```bash
docker build -t risk-system-agent:latest .
```

### 2. 运行容器

```bash
docker run -d \
  --name risk-system-agent \
  -p 8000:8000 \
  -e DEMO_MODE=true \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  risk-system-agent:latest
```

### 3. 使用 Docker Compose

```bash
# 启动服务（Demo 模式）
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

## 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `DEMO_MODE` | 是否启用 Demo 模式（无需 Redis/PostgreSQL） | `true` |
| `LOG_LEVEL` | 日志级别 | `INFO` |
| `PORT` | 服务端口 | `8000` |

## 生产环境部署

### 1. 构建生产镜像

```bash
docker build -t risk-system-agent:prod .
```

### 2. 配置环境变量

创建 `.env` 文件：

```env
DEMO_MODE=false
LOG_LEVEL=INFO
PORT=8000
REDIS_HOST=redis
REDIS_PORT=6379
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
```

### 3. 使用 Docker Compose（包含 Redis 和 PostgreSQL）

取消注释 `docker-compose.yml` 中的 Redis 和 PostgreSQL 服务，然后启动：

```bash
docker-compose up -d
```

## 镜像说明

### 多阶段构建

1. **阶段1（frontend-builder）**：
   - 使用 Node.js 20 Alpine 镜像
   - 安装前端依赖
   - 构建前端生产版本

2. **阶段2（Python 运行时）**：
   - 使用 Python 3.11 Slim 镜像
   - 安装系统依赖和 Python 包
   - 复制后端代码和前端构建产物
   - 配置启动命令

### 镜像大小优化

- 使用 Alpine/Slim 基础镜像
- 多阶段构建，只保留运行时需要的文件
- 清理 apt 缓存和 pip 缓存

## 健康检查

镜像包含健康检查配置：

```bash
# 手动检查
curl http://localhost:8000/health
```

## 访问应用

- **前端界面**：http://localhost:8000
- **API 文档**：http://localhost:8000/docs
- **健康检查**：http://localhost:8000/health

## 故障排查

### 1. 查看容器日志

```bash
docker logs risk-system-agent
# 或
docker-compose logs -f app
```

### 2. 进入容器调试

```bash
docker exec -it risk-system-agent /bin/bash
```

### 3. 检查端口占用

```bash
# Windows
netstat -ano | findstr :8000

# Linux/Mac
lsof -i :8000
```

## 注意事项

1. **数据持久化**：确保挂载 `data` 和 `logs` 目录以持久化数据
2. **Demo 模式**：默认启用 Demo 模式，无需外部中间件
3. **生产环境**：生产环境需要配置 Redis 和 PostgreSQL
4. **前端 API 地址**：前端构建时会使用环境变量 `VITE_API_BASE_URL`，默认为 `http://localhost:8000`

## 构建参数

可以通过构建参数自定义镜像：

```bash
docker build \
  --build-arg PYTHON_VERSION=3.11 \
  --build-arg NODE_VERSION=20 \
  -t risk-system-agent:custom .
```

