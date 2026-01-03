"""特征存储服务"""
from typing import Dict, List, Any, Optional
from loguru import logger
from .redis_client import RedisClient


class FeatureStore:
    """特征存储服务"""
    
    def __init__(self, redis_client: Optional[RedisClient] = None,
                 config: Optional[Dict[str, Any]] = None):
        """
        初始化特征存储
        
        Args:
            redis_client: Redis客户端
            config: 配置字典
        """
        self.config = config or {}
        self.redis_client = redis_client or RedisClient(config.get('redis', {}))
        self.default_ttl = config.get('cache_ttl', 3600)
        self.key_prefix = config.get('key_prefix', 'feature:')
        self.logger = logger.bind(component="FeatureStore")
    
    def _make_key(self, feature_name: str, entity_id: str) -> str:
        """生成特征键"""
        return f"{self.key_prefix}{feature_name}:{entity_id}"
    
    def save_feature(self, feature_name: str, entity_id: str, 
                    feature_value: Any, ttl: Optional[int] = None) -> bool:
        """
        保存特征
        
        Args:
            feature_name: 特征名称
            entity_id: 实体ID（如customer_id）
            feature_value: 特征值
            ttl: 过期时间（秒）
            
        Returns:
            是否保存成功
        """
        key = self._make_key(feature_name, entity_id)
        ttl = ttl or self.default_ttl
        
        success = self.redis_client.set(key, feature_value, ttl)
        if success:
            self.logger.debug(f"保存特征: {feature_name} for {entity_id}")
        return success
    
    def get_feature(self, feature_name: str, entity_id: str) -> Optional[Any]:
        """
        获取特征
        
        Args:
            feature_name: 特征名称
            entity_id: 实体ID
            
        Returns:
            特征值
        """
        key = self._make_key(feature_name, entity_id)
        value = self.redis_client.get(key)
        
        if value is not None:
            self.logger.debug(f"获取特征: {feature_name} for {entity_id}")
        else:
            self.logger.debug(f"特征不存在: {feature_name} for {entity_id}")
        
        return value
    
    def get_features(self, entity_id: str, feature_names: List[str]) -> Dict[str, Any]:
        """
        批量获取特征
        
        Args:
            entity_id: 实体ID
            feature_names: 特征名称列表
            
        Returns:
            特征字典
        """
        features = {}
        for feature_name in feature_names:
            value = self.get_feature(feature_name, entity_id)
            if value is not None:
                features[feature_name] = value
        
        return features
    
    def delete_feature(self, feature_name: str, entity_id: str) -> bool:
        """删除特征"""
        key = self._make_key(feature_name, entity_id)
        return self.redis_client.delete(key)

