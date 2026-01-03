"""特征管道"""
from typing import Dict, List, Any, Optional
from loguru import logger
from .base_feature import BaseFeature


class FeaturePipeline:
    """特征提取管道"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化特征管道
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.features: Dict[str, BaseFeature] = {}
        self.logger = logger.bind(component="FeaturePipeline")
    
    def register_feature(self, feature: BaseFeature):
        """注册特征提取器"""
        self.features[feature.feature_name] = feature
        self.logger.info(f"注册特征: {feature.feature_name}")
    
    def extract(self, data: Dict[str, Any], 
                feature_names: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        提取特征
        
        Args:
            data: 输入数据
            feature_names: 要提取的特征名称列表（None表示提取所有）
            
        Returns:
            特征字典
        """
        features = {}
        names = feature_names or list(self.features.keys())
        
        for name in names:
            if name not in self.features:
                self.logger.warning(f"未找到特征提取器: {name}")
                continue
            
            try:
                feature = self.features[name]
                value = feature.extract(data)
                
                if feature.validate(value):
                    value = feature.transform(value)
                    features[name] = value
                else:
                    self.logger.warning(f"特征 {name} 验证失败")
            except Exception as e:
                self.logger.error(f"提取特征 {name} 失败: {e}")
        
        return features
    
    def extract_batch(self, data_list: List[Dict[str, Any]],
                     feature_names: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """批量提取特征"""
        return [self.extract(data, feature_names) for data in data_list]

