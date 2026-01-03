"""特征查询服务"""
from typing import Dict, List, Any, Optional
from loguru import logger
from ..feature_storage import FeatureStore
from ..feature_engineering import FeaturePipeline


class FeatureQueryService:
    """特征查询服务"""
    
    def __init__(self, feature_store: FeatureStore,
                 feature_pipeline: FeaturePipeline,
                 config: Optional[Dict[str, Any]] = None):
        """
        初始化特征查询服务
        
        Args:
            feature_store: 特征存储
            feature_pipeline: 特征管道
            config: 配置字典
        """
        self.feature_store = feature_store
        self.feature_pipeline = feature_pipeline
        self.config = config or {}
        self.logger = logger.bind(component="FeatureQueryService")
    
    def get_features(self, entity_id: str, 
                    feature_names: List[str],
                    use_cache: bool = True) -> Dict[str, Any]:
        """
        获取特征
        
        Args:
            entity_id: 实体ID
            feature_names: 特征名称列表
            use_cache: 是否使用缓存
            
        Returns:
            特征字典
        """
        features = {}
        
        if use_cache:
            # 从缓存获取
            cached_features = self.feature_store.get_features(entity_id, feature_names)
            features.update(cached_features)
            
            # 检查缺失的特征
            missing_features = [name for name in feature_names if name not in features]
            if missing_features:
                self.logger.debug(f"缓存未命中，需要计算特征: {missing_features}")
        else:
            missing_features = feature_names
        
        # 计算缺失的特征（需要原始数据）
        if missing_features:
            # MVP实现：需要从数据源获取原始数据
            # 实际实现中应该从数据仓库获取
            self.logger.warning("特征计算需要原始数据，MVP版本暂不支持")
        
        return features
    
    def compute_features(self, entity_id: str, raw_data: Dict[str, Any],
                        feature_names: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        计算特征
        
        Args:
            entity_id: 实体ID
            raw_data: 原始数据
            feature_names: 特征名称列表（None表示计算所有）
            
        Returns:
            特征字典
        """
        features = self.feature_pipeline.extract(raw_data, feature_names)
        
        # 保存到缓存
        for name, value in features.items():
            self.feature_store.save_feature(name, entity_id, value)
        
        return features

