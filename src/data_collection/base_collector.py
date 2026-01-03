"""数据采集器基类"""
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from datetime import datetime
from loguru import logger


class BaseCollector(ABC):
    """数据采集器基类"""
    
    def __init__(self, source_name: str, config: Optional[Dict[str, Any]] = None):
        """
        初始化采集器
        
        Args:
            source_name: 数据源名称
            config: 配置字典
        """
        self.source_name = source_name
        self.config = config or {}
        self.logger = logger.bind(source=source_name)
    
    @abstractmethod
    def collect(self, start_time: Optional[datetime] = None, 
                end_time: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """
        采集数据
        
        Args:
            start_time: 开始时间
            end_time: 结束时间
            
        Returns:
            采集到的数据列表
        """
        pass
    
    @abstractmethod
    def validate(self, data: Dict[str, Any]) -> bool:
        """
        验证数据
        
        Args:
            data: 待验证的数据
            
        Returns:
            验证是否通过
        """
        pass
    
    def transform(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        转换数据格式（可选实现）
        
        Args:
            data: 原始数据
            
        Returns:
            转换后的数据
        """
        return data
    
    def collect_batch(self, batch_size: int = 1000) -> List[Dict[str, Any]]:
        """
        批量采集数据
        
        Args:
            batch_size: 批次大小
            
        Returns:
            采集到的数据列表
        """
        self.logger.info(f"开始批量采集，批次大小: {batch_size}")
        data = self.collect()
        
        # 数据验证和转换
        validated_data = []
        for item in data:
            if self.validate(item):
                transformed = self.transform(item)
                validated_data.append(transformed)
            else:
                self.logger.warning(f"数据验证失败: {item}")
        
        self.logger.info(f"采集完成，共 {len(validated_data)} 条有效数据")
        return validated_data

