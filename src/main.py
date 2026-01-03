"""主程序入口"""
import os
import sys
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
from loguru import logger
from config import is_demo_mode, load_config

# 确保日志目录存在
Path("logs").mkdir(exist_ok=True)

# 配置日志
log_level = os.getenv("LOG_LEVEL", "INFO")
logger.remove()
logger.add(sys.stdout, format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{function}:{line} | {message}", level=log_level)
logger.add("logs/risk_system.log", rotation="100 MB", retention="30 days", level=log_level)

# 检测 Demo 模式
demo_mode = is_demo_mode()
if demo_mode:
    logger.info("=" * 60)
    logger.info("Demo 模式已启用 - 使用内存存储和 SQLite（无中间件）")
    logger.info("=" * 60)
else:
    logger.info("生产模式 - 需要 Redis、PostgreSQL、Kafka 等中间件")

# 加载配置
config = load_config()

# 创建FastAPI应用
app = FastAPI(
    title="银行风控智能体系统",
    description="银行风控智能体系统API",
    version="1.0.0"
)

# 添加 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 检查静态文件目录
static_dir = Path("static")
has_static_files = static_dir.exists() and static_dir.is_dir()
if has_static_files:
    # 挂载静态资源（JS、CSS、图片等）
    assets_dir = static_dir / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")
    logger.info("前端静态文件服务已启用")

# 初始化服务组件
try:
    from feature_storage.feature_store import FeatureStore
    from feature_service.query_service import FeatureQueryService
    from rule_engine.engine import RuleEngine
    from monitoring.business.monitor import BusinessMonitor
    from monitoring.system.monitor import SystemMonitor
    
    # 初始化特征存储和服务
    feature_store = FeatureStore(config=config.get('feature_storage', {}))
    feature_query_service = FeatureQueryService(feature_store, config)
    
    # 初始化规则引擎
    rule_engine = RuleEngine(config.get('rule_engine', {}))
    
    # 初始化监控
    business_monitor = BusinessMonitor(config.get('monitoring', {}))
    system_monitor = SystemMonitor(config.get('monitoring', {}))
    
    logger.info("服务组件初始化完成")
except Exception as e:
    logger.error(f"服务组件初始化失败: {e}")
    # 设置为 None，API 路由会处理错误
    feature_query_service = None
    rule_engine = None
    business_monitor = None
    system_monitor = None


@app.get("/")
async def root():
    """根路径"""
    # 如果存在前端静态文件，优先返回前端页面
    if has_static_files:
        index_file = static_dir / "index.html"
        if index_file.exists():
            return FileResponse(index_file)
    
    # 否则返回 API 信息
    return {
        "name": "银行风控智能体系统",
        "version": "1.0.0",
        "status": "running",
        "phase": "阶段一：基础建设（MVP）",
        "demo_mode": demo_mode
    }


@app.get("/health")
async def health():
    """健康检查"""
    return {"status": "healthy", "demo_mode": demo_mode}


# 特征服务 API
class FeatureRequest(BaseModel):
    """特征请求模型"""
    entity_id: str
    feature_names: List[str]
    use_cache: bool = True


@app.post("/api/features")
async def get_features(request: FeatureRequest):
    """获取特征"""
    if not feature_query_service:
        raise HTTPException(status_code=503, detail="特征服务未初始化")
    
    try:
        features = feature_query_service.get_features(
            request.entity_id,
            request.feature_names,
            request.use_cache
        )
        return {
            "entity_id": request.entity_id,
            "features": features,
            "cached": request.use_cache
        }
    except Exception as e:
        logger.error(f"获取特征失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# 规则引擎 API
class RuleEvaluateRequest(BaseModel):
    """规则评估请求模型"""
    customer_id: str
    transaction_amount: Optional[float] = None
    transaction_type: Optional[str] = None
    context: Optional[Dict[str, Any]] = None


@app.post("/api/rules/evaluate")
async def evaluate_rule(request: RuleEvaluateRequest):
    """规则评估"""
    if not rule_engine:
        raise HTTPException(status_code=503, detail="规则引擎未初始化")
    
    try:
        # 构建评估上下文
        context = request.context or {}
        context.update({
            'customer_id': request.customer_id,
            'transaction_amount': request.transaction_amount,
            'transaction_type': request.transaction_type
        })
        
        # 执行规则评估
        result = rule_engine.evaluate(context)
        return result
    except Exception as e:
        logger.error(f"规则评估失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# 监控 API
@app.get("/api/monitoring/business")
async def get_business_metrics():
    """获取业务指标"""
    if not business_monitor:
        raise HTTPException(status_code=503, detail="业务监控未初始化")
    
    try:
        metrics = business_monitor.get_metrics()
        return metrics
    except Exception as e:
        logger.error(f"获取业务指标失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/monitoring/system")
async def get_system_metrics():
    """获取系统指标"""
    if not system_monitor:
        raise HTTPException(status_code=503, detail="系统监控未初始化")
    
    try:
        metrics = system_monitor.get_metrics()
        return metrics
    except Exception as e:
        logger.error(f"获取系统指标失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# SPA 路由支持：所有非 API 路由返回 index.html（必须在所有 API 路由之后注册）
if has_static_files:
    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        """服务前端 SPA 应用"""
        # 跳过 API 和健康检查路由（这些应该已经被上面的路由处理了）
        if full_path.startswith("api/") or full_path == "health":
            raise HTTPException(status_code=404, detail="Not found")
        
        # 检查是否为静态资源文件
        static_file = static_dir / full_path
        if static_file.exists() and static_file.is_file():
            return FileResponse(static_file)
        
        # 其他路由返回 index.html（SPA 路由）
        index_file = static_dir / "index.html"
        if index_file.exists():
            return FileResponse(index_file)
        
        raise HTTPException(status_code=404, detail="Not found")


if __name__ == "__main__":
    import uvicorn
    
    # 从环境变量或配置获取端口
    port = int(os.getenv("PORT", config.get('server', {}).get('port', 8000)))
    
    logger.info(f"启动服务，端口: {port}, Demo 模式: {demo_mode}")
    uvicorn.run(app, host="0.0.0.0", port=port)

