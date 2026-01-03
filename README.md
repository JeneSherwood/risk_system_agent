# 银行风控智能体系统

## 项目简介

银行风控智能体系统是一个实时、精准、智能、可解释的风险管理闭环系统。通过整合规则引擎与AI算法形成双核决策流，实现从贷前、贷中到贷后的全景风控。

## 项目结构

```
risk_system_agent/
├── src/                      # 源代码目录
│   ├── data_collection/      # 数据采集模块
│   ├── data_storage/         # 数据存储模块
│   ├── streaming/            # 流式计算模块
│   ├── data_quality/         # 数据质量模块
│   ├── feature_storage/      # 特征存储模块
│   ├── feature_engineering/  # 特征工程模块
│   ├── feature_service/      # 特征服务模块
│   ├── rule_engine/          # 规则引擎模块
│   └── monitoring/           # 监控模块
├── config/                   # 配置文件
├── docs/                     # 文档
├── scripts/                  # 脚本
├── issues/                   # 任务文档
└── requirements.txt          # 依赖列表
```

## 阶段一：基础建设（MVP）

当前实现为最小可用版本（MVP），包含以下核心功能：

### 模块1：数据采集与整合层
- 多源数据采集接口
- 数据存储基础框架
- 流式计算基础架构
- 数据质量监控基础
- 特征存储服务

### 模块2：特征工程层
- 特征工程框架
- 基础特征提取器
- 特征服务API

### 模块3：规则引擎
- 规则引擎核心框架
- 规则配置与管理
- 规则执行引擎

### 模块4：基础监控体系
- 业务指标监控
- 系统指标监控

## 技术栈

- Python 3.9+
- FastAPI（API服务）
- Redis（特征存储）
- Kafka（消息队列，可选）
- Pandas/NumPy（数据处理）

## 安装与运行

```bash
# 安装依赖
pip install -r requirements.txt

# 运行服务
python -m src.main
```

## 开发规范

- 遵循KISS原则：优先选择简单直接的实现方式
- 遵循YAGNI原则：只实现当前需求明确要求的功能
- 遵循SOLID原则：保证代码结构的高内聚、低耦合

## 文档

详细设计文档请参考：
- `银行风控智能体应用详细设计.md`
- `issues/阶段一实施计划.md`

