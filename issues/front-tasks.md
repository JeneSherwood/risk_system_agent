# 银行风控智能体系统 - 前端工程设计文档

## 项目概述

本文档详细说明银行风控智能体系统前端部分的设计与实现方案。前端采用 **React + TypeScript + Vite + Ant Design** 技术栈，遵循 **扁平化设计（Flat Design）** 风格，为 B 端后台系统提供清晰、高效的用户界面。

## 设计原则

### 扁平化设计核心原则

1. **材质与质感**：纯色平面，无阴影、渐变、纹理
2. **层级表达**：通过字号、粗细、颜色深浅和留白表达层级
3. **交互反馈**：以颜色变化为主，避免位置或形状大幅改变
4. **整体氛围**：轻量、理性、现代，像排版工整的信息海报

### 色彩方案

- **主色调**：蓝色系（#1890ff）- 专业、可信
- **辅助色**：灰色系（#f0f0f0, #d9d9d9, #595959）- 中性、清晰
- **状态色**：
  - 成功：绿色（#52c41a）
  - 警告：橙色（#faad14）
  - 危险：红色（#ff4d4f）
  - 信息：蓝色（#1890ff）

### 布局结构

```
┌─────────────────────────────────────────┐
│  Header (顶部导航栏)                      │
├──────────┬───────────────────────────────┤
│          │                               │
│ Sidebar  │  Main Content Area            │
│ (侧边栏) │  (主内容区)                    │
│          │                               │
│          │                               │
└──────────┴───────────────────────────────┘
```

## 技术栈

- **框架**：React 18+
- **语言**：TypeScript 5+
- **构建工具**：Vite 5+
- **UI 组件库**：Ant Design 5+
- **路由**：React Router 6+
- **HTTP 客户端**：Axios
- **图表库**：ECharts（可选，用于监控图表）

## 项目结构

```
frontend/
├── public/                    # 静态资源
│   ├── favicon.ico
│   └── index.html
├── src/
│   ├── components/            # 公共组件
│   │   ├── Layout/            # 布局组件
│   │   │   ├── AppLayout.tsx  # 主布局
│   │   │   ├── Header.tsx      # 顶部导航
│   │   │   └── Sidebar.tsx    # 侧边栏
│   │   ├── Charts/            # 图表组件
│   │   │   ├── MetricCard.tsx # 指标卡片
│   │   │   └── LineChart.tsx  # 折线图
│   │   └── Common/            # 通用组件
│   │       ├── Loading.tsx    # 加载组件
│   │       └── ErrorBoundary.tsx # 错误边界
│   ├── pages/                 # 页面组件
│   │   ├── Dashboard/         # 仪表盘
│   │   │   └── index.tsx
│   │   ├── FeatureEngineering/ # 特征工程
│   │   │   ├── index.tsx
│   │   │   ├── FeatureList.tsx
│   │   │   └── FeatureQuery.tsx
│   │   ├── RuleEngine/        # 规则引擎
│   │   │   ├── index.tsx
│   │   │   ├── RuleList.tsx
│   │   │   └── RuleEditor.tsx
│   │   ├── Monitoring/        # 监控中心
│   │   │   ├── index.tsx
│   │   │   ├── BusinessMetrics.tsx
│   │   │   └── SystemMetrics.tsx
│   │   └── Settings/          # 系统设置
│   │       └── index.tsx
│   ├── services/              # API 服务
│   │   ├── api.ts             # API 客户端
│   │   ├── feature.ts         # 特征服务
│   │   ├── rule.ts            # 规则服务
│   │   └── monitoring.ts     # 监控服务
│   ├── types/                 # TypeScript 类型
│   │   ├── api.ts             # API 类型
│   │   ├── feature.ts         # 特征类型
│   │   ├── rule.ts            # 规则类型
│   │   └── monitoring.ts      # 监控类型
│   ├── utils/                 # 工具函数
│   │   ├── request.ts         # 请求封装
│   │   ├── format.ts          # 格式化工具
│   │   └── constants.ts       # 常量定义
│   ├── styles/                # 样式文件
│   │   ├── theme.less         # Ant Design 主题定制
│   │   └── global.less        # 全局样式
│   ├── App.tsx                # 根组件
│   ├── main.tsx               # 入口文件
│   └── vite-env.d.ts          # Vite 类型声明
├── .env                       # 环境变量（本地）
├── .env.production            # 生产环境变量
├── .gitignore
├── index.html
├── package.json
├── tsconfig.json
├── tsconfig.node.json
├── vite.config.ts
└── README.md
```

## 功能模块设计

### 1. 仪表盘（Dashboard）

**功能描述**：系统概览页面，展示关键指标和系统状态

**页面元素**：
- 系统信息卡片（系统名称、版本、状态、阶段）
- 实时指标卡片（交易量、拦截率、响应时间等）
- 风险事件统计图表
- 系统健康状态指示器
- 快速操作入口

**API 调用**：
- `GET /` - 获取系统信息
- `GET /health` - 健康检查
- `GET /api/monitoring/business` - 业务指标
- `GET /api/monitoring/system` - 系统指标

### 2. 特征工程（FeatureEngineering）

**功能描述**：特征查询和管理页面

**页面元素**：
- 特征查询表单（实体ID、特征名称列表）
- 特征结果展示表格
- 特征列表展示
- 特征计算状态

**API 调用**：
- `POST /api/features` - 获取特征

**交互流程**：
1. 用户输入实体ID和特征名称
2. 点击查询按钮
3. 显示加载状态
4. 展示特征结果（表格形式）
5. 支持缓存开关

### 3. 规则引擎（RuleEngine）

**功能描述**：规则管理和测试页面

**页面元素**：
- 规则列表（表格展示）
- 规则创建/编辑表单
- 规则执行测试表单
- 规则执行结果展示

**API 调用**：
- `POST /api/rules/evaluate` - 规则评估

**交互流程**：
1. 查看规则列表
2. 创建/编辑规则（表单）
3. 执行规则测试（输入客户ID、交易金额等）
4. 查看评估结果

### 4. 监控中心（Monitoring）

**功能描述**：业务和系统指标监控页面

**页面元素**：
- 业务指标卡片（交易量、拦截率、误报率、漏报率）
- 系统指标卡片（请求数、响应时间、错误率、吞吐量）
- 指标趋势图表（折线图）
- 告警列表

**API 调用**：
- `GET /api/monitoring/business` - 业务指标
- `GET /api/monitoring/system` - 系统指标

**数据展示**：
- 使用卡片展示关键指标
- 使用折线图展示趋势
- 实时刷新（可配置刷新间隔）

### 5. 系统设置（Settings）

**功能描述**：系统配置和日志查看页面

**页面元素**：
- 系统配置表单
- 日志查看器
- 环境信息展示

## 实现步骤

### 阶段一：项目初始化

1. **创建项目**
   ```bash
   npm create vite@latest frontend -- --template react-ts
   cd frontend
   ```

2. **安装依赖**
   ```bash
   npm install
   npm install antd axios react-router-dom
   npm install -D @types/node less
   ```

3. **配置 Vite**
   - 配置代理（开发环境）
   - 配置路径别名
   - 配置 Less 支持

4. **配置 Ant Design 主题**
   - 定制扁平化设计主题
   - 配置颜色、字体、间距

### 阶段二：基础架构

1. **API 服务层**
   - 封装 Axios 请求
   - 定义 API 类型
   - 实现错误处理

2. **路由配置**
   - 配置 React Router
   - 定义路由表
   - 实现路由守卫（如需要）

3. **布局组件**
   - 实现 AppLayout
   - 实现 Header
   - 实现 Sidebar

### 阶段三：页面实现

1. **仪表盘页面**
   - 系统信息展示
   - 指标卡片组件
   - 数据获取和展示

2. **特征工程页面**
   - 查询表单
   - 结果表格
   - 交互逻辑

3. **规则引擎页面**
   - 规则列表
   - 规则编辑器
   - 测试功能

4. **监控中心页面**
   - 指标卡片
   - 图表组件
   - 实时刷新

5. **系统设置页面**
   - 配置表单
   - 日志查看

### 阶段四：优化与完善

1. **样式优化**
   - 扁平化设计细节调整
   - 响应式布局优化
   - 交互反馈优化

2. **性能优化**
   - 代码分割
   - 懒加载
   - 请求缓存

3. **错误处理**
   - 错误边界
   - 错误提示
   - 异常恢复

## 扁平化设计实现细节

### 1. Ant Design 主题定制

```less
// theme.less
@primary-color: #1890ff;
@success-color: #52c41a;
@warning-color: #faad14;
@error-color: #ff4d4f;

// 移除阴影
@shadow-1-down: none;
@shadow-2: none;
@box-shadow-base: none;

// 扁平化按钮
@btn-shadow: none;
@btn-primary-shadow: none;

// 扁平化卡片
@card-shadow: none;
@card-head-background: transparent;
```

### 2. 组件样式规范

- **按钮**：纯色背景，无阴影，悬停时颜色变深/变浅
- **卡片**：纯色背景，清晰边框，无阴影
- **表格**：简洁边框，清晰分隔
- **表单**：扁平化输入框，无内阴影

### 3. 交互反馈

- **悬停效果**：颜色变化（opacity 或颜色值调整）
- **点击效果**：短暂的颜色加深
- **加载状态**：简洁的加载动画
- **状态变化**：颜色切换，无动画过渡

## 环境变量配置

### 开发环境 (.env)

```
VITE_API_BASE_URL=http://localhost:8000
VITE_APP_TITLE=银行风控智能体系统
```

### 生产环境 (.env.production)

```
VITE_API_BASE_URL=https://your-api-domain.zeabur.app
VITE_APP_TITLE=银行风控智能体系统
```

## 部署配置

### Vite 配置 (vite.config.ts)

```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, 'src'),
    },
  },
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
```

### Zeabur 部署配置

1. **构建命令**：`npm install && npm run build`
2. **启动命令**：`npx serve -s dist -l 3000`
3. **环境变量**：在 Zeabur 控制台配置 `VITE_API_BASE_URL`

## 开发规范

### 代码规范

1. **组件命名**：PascalCase（如 `FeatureList.tsx`）
2. **文件命名**：与组件名一致
3. **类型定义**：使用 TypeScript，避免 any
4. **样式组织**：使用 CSS Modules 或 Less，避免内联样式

### 组件设计原则

1. **单一职责**：每个组件只负责一个功能
2. **可复用性**：公共逻辑提取为公共组件
3. **类型安全**：充分利用 TypeScript 类型系统
4. **性能优化**：合理使用 React.memo、useMemo、useCallback

## 测试计划

### 功能测试

1. **页面加载测试**：验证所有页面正常加载
2. **API 调用测试**：验证所有 API 调用正常
3. **交互测试**：验证用户交互流程
4. **响应式测试**：验证不同屏幕尺寸适配

### 兼容性测试

1. **浏览器兼容**：Chrome、Firefox、Safari、Edge
2. **屏幕尺寸**：桌面端（1920x1080）、平板（768x1024）、移动端（375x667）

## 后续优化

1. **数据可视化增强**：集成 ECharts 或 D3.js
2. **实时数据推送**：WebSocket 支持
3. **国际化支持**：i18n 多语言
4. **权限管理**