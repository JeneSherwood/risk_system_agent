"""数据存储基类"""
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from loguru import logger


class BaseStorage(ABC):
    """数据存储基类"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化存储
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.logger = logger.bind(component="BaseStorage")
    
    @abstractmethod
    def save(self, data: Dict[str, Any], table_name: str) -> bool:
        """
        保存数据
        
        Args:
            data: 待保存的数据
            table_name: 表名
            
        Returns:
            是否保存成功
        """
        pass
    
    @abstractmethod
    def query(self, table_name: str, conditions: Optional[Dict[str, Any]] = None,
              limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        查询数据
        
        Args:
            table_name: 表名
            conditions: 查询条件
            limit: 限制条数
            
        Returns:
            查询结果列表
        """
        pass
    
    @abstractmethod
    def batch_save(self, data_list: List[Dict[str, Any]], table_name: str) -> int:
        """
        批量保存数据
        
        Args:
            data_list: 待保存的数据列表
            table_name: 表名
            
        Returns:
            成功保存的记录数
        """
        pass

