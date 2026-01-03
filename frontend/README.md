# 银行风控智能体系统 - 前端

## 技术栈

- **React 19** - UI 框架
- **TypeScript** - 类型安全
- **Vite** - 构建工具
- **Ant Design 5** - UI 组件库
- **React Router 6** - 路由管理
- **Axios** - HTTP 客户端

## 设计风格

采用 **扁平化设计（Flat Design）** 风格：
- 纯色平面，无阴影、渐变
- 通过字号、粗细、颜色深浅表达层级
- 交互反馈以颜色变化为主
- 整体氛围轻量、理性、现代

## 项目结构

```
frontend/
├── src/
│   ├── components/     # 公共组件
│   │   ├── Layout/     # 布局组件
│   │   ├── Charts/      # 图表组件
│   │   └── Common/      # 通用组件
│   ├── pages/          # 页面组件
│   │   ├── Dashboard/  # 仪表盘
│   │   ├── FeatureEngineering/ # 特征工程
│   │   ├── RuleEngine/ # 规则引擎
│   │   ├── Monitoring/ # 监控中心
│   │   └── Settings/   # 系统设置
│   ├── services/       # API 服务
│   ├── types/          # TypeScript 类型
│   ├── utils/          # 工具函数
│   └── styles/         # 样式文件
├── .env                # 环境变量（本地）
└── package.json
```

## 安装与运行

### 1. 安装依赖

```bash
npm install
```

### 2. 配置环境变量

创建 `.env` 文件（已提供示例）：

```
VITE_API_BASE_URL=http://localhost:8000
VITE_APP_TITLE=银行风控智能体系统
```

### 3. 启动开发服务器

```bash
npm run dev
```

访问 `http://localhost:5173`

### 4. 构建生产版本

```bash
npm run build
```

构建产物在 `dist` 目录。

### 5. 预览生产构建

```bash
npm run preview
```

## 功能模块

### 1. 仪表盘（Dashboard）
- 系统信息展示
- 实时业务指标
- 系统性能指标

### 2. 特征工程（FeatureEngineering）
- 特征查询
- 特征结果展示

### 3. 规则引擎（RuleEngine）
- 规则评估测试
- 评估结果展示

### 4. 监控中心（Monitoring）
- 业务指标监控
- 系统指标监控
- 自动刷新功能

### 5. 系统设置（Settings）
- 系统信息查看
- 环境配置查看

## API 接口

前端通过以下接口与后端通信：

- `GET /` - 获取系统信息
- `GET /health` - 健康检查
- `POST /api/features` - 获取特征
- `POST /api/rules/evaluate` - 规则评估
- `GET /api/monitoring/business` - 业务指标
- `GET /api/monitoring/system` - 系统指标

## 开发规范

1. **组件命名**：使用 PascalCase
2. **文件命名**：与组件名一致
3. **类型定义**：使用 TypeScript，避免 any
4. **样式组织**：使用 Less 和 Ant Design 主题定制

## 部署

### Zeabur 部署

1. 将代码推送到 Git 仓库
2. 在 Zeabur 中创建新服务
3. 选择前端目录作为根目录
4. 配置构建命令：`npm install && npm run build`
5. 配置启动命令：`npx serve -s dist -l 3000`
6. 配置环境变量：`VITE_API_BASE_URL`

## 注意事项

- 确保后端服务已启动（默认 `http://localhost:8000`）
- 开发环境使用 Vite 代理，生产环境需要配置正确的 API 地址
- 扁平化设计主题已通过 Ant Design ConfigProvider 配置
