"""特征基类"""
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from loguru import logger


class BaseFeature(ABC):
    """特征基类"""
    
    def __init__(self, feature_name: str, config: Optional[Dict[str, Any]] = None):
        """
        初始化特征
        
        Args:
            feature_name: 特征名称
            config: 配置字典
        """
        self.feature_name = feature_name
        self.config = config or {}
        self.logger = logger.bind(feature=feature_name)
    
    @abstractmethod
    def extract(self, data: Dict[str, Any]) -> Any:
        """
        提取特征
        
        Args:
            data: 输入数据
            
        Returns:
            特征值
        """
        pass
    
    def validate(self, value: Any) -> bool:
        """
        验证特征值
        
        Args:
            value: 特征值
            
        Returns:
            是否有效
        """
        return value is not None
    
    def transform(self, value: Any) -> Any:
        """
        转换特征值（可选实现）
        
        Args:
            value: 原始特征值
            
        Returns:
            转换后的特征值
        """
        return value

