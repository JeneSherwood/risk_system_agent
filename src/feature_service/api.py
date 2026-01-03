"""特征服务API"""
from typing import Dict, List, Any, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from loguru import logger
from .query_service import FeatureQueryService


class FeatureRequest(BaseModel):
    """特征请求模型"""
    entity_id: str
    feature_names: List[str]
    use_cache: bool = True


class FeatureResponse(BaseModel):
    """特征响应模型"""
    entity_id: str
    features: Dict[str, Any]
    cached: bool


class FeatureServiceAPI:
    """特征服务API"""
    
    def __init__(self, query_service: FeatureQueryService):
        """
        初始化API服务
        
        Args:
            query_service: 特征查询服务
        """
        self.query_service = query_service
        self.app = FastAPI(title="特征服务API", version="1.0.0")
        self.logger = logger.bind(component="FeatureServiceAPI")
        self._setup_routes()
    
    def _setup_routes(self):
        """设置路由"""
        
        @self.app.get("/health")
        async def health_check():
            """健康检查"""
            return {"status": "healthy"}
        
        @self.app.post("/features", response_model=FeatureResponse)
        async def get_features(request: FeatureRequest):
            """获取特征"""
            try:
                features = self.query_service.get_features(
                    request.entity_id,
                    request.feature_names,
                    request.use_cache
                )
                
                return FeatureResponse(
                    entity_id=request.entity_id,
                    features=features,
                    cached=request.use_cache
                )
            except Exception as e:
                self.logger.error(f"获取特征失败: {e}")
                raise HTTPException(status_code=500, detail=str(e))

