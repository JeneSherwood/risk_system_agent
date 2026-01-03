"""数据仓库接口"""
from typing import Dict, List, Any, Optional
from datetime import datetime
from loguru import logger
from config import is_demo_mode
from .base_storage import BaseStorage
from .sqlite_storage import SQLiteStorage


class DataWarehouse(BaseStorage):
    """数据仓库接口
    
    支持 Demo 模式，自动选择存储后端：
    - Demo 模式：使用 SQLite 存储（持久化）
    - 非 Demo 模式：使用内存存储（MVP实现）
    生产环境应集成ClickHouse/Hive等
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.config = config or {}
        self.demo_mode = is_demo_mode()
        self.partition_strategy = config.get('partition_strategy', 'daily')
        
        # Demo 模式使用 SQLite，否则使用内存存储
        if self.demo_mode:
            # 合并配置
            storage_config = {
                'data_dir': config.get('data_dir', './data'),
                'db_path': config.get('db_path', './data/risk_system.db')
            }
            self.sqlite_storage = SQLiteStorage(storage_config)
            self.storage = None
            self.logger.info("数据仓库初始化完成（Demo 模式：SQLite存储）")
        else:
            self.storage: Dict[str, List[Dict[str, Any]]] = {}
            self.sqlite_storage = None
            self.logger.info("数据仓库初始化完成（MVP：内存存储）")
    
    def save(self, data: Dict[str, Any], table_name: str) -> bool:
        """
        保存单条数据
        
        Args:
            data: 待保存的数据
            table_name: 表名
            
        Returns:
            是否保存成功
        """
        if self.sqlite_storage:
            return self.sqlite_storage.save(data, table_name)
        
        # 内存存储模式
        try:
            if table_name not in self.storage:
                self.storage[table_name] = []
            
            # 添加时间戳
            data['_insert_time'] = datetime.now().isoformat()
            self.storage[table_name].append(data)
            
            self.logger.debug(f"保存数据到 {table_name}: {data.get('id', 'N/A')}")
            return True
        except Exception as e:
            self.logger.error(f"保存数据失败: {e}")
            return False
    
    def batch_save(self, data_list: List[Dict[str, Any]], table_name: str) -> int:
        """
        批量保存数据
        
        Args:
            data_list: 待保存的数据列表
            table_name: 表名
            
        Returns:
            成功保存的记录数
        """
        if not data_list:
            return 0
        
        if self.sqlite_storage:
            return self.sqlite_storage.batch_save(data_list, table_name)
        
        # 内存存储模式
        try:
            if table_name not in self.storage:
                self.storage[table_name] = []
            
            insert_time = datetime.now().isoformat()
            for data in data_list:
                data['_insert_time'] = insert_time
                self.storage[table_name].append(data)
            
            count = len(data_list)
            self.logger.info(f"批量保存 {count} 条数据到 {table_name}")
            return count
        except Exception as e:
            self.logger.error(f"批量保存失败: {e}")
            return 0
    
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
        if self.sqlite_storage:
            return self.sqlite_storage.query(table_name, conditions, limit)
        
        # 内存存储模式
        if table_name not in self.storage:
            return []
        
        results = self.storage[table_name]
        
        # 应用查询条件（MVP实现：简单匹配）
        if conditions:
            filtered_results = []
            for item in results:
                match = True
                for key, value in conditions.items():
                    if item.get(key) != value:
                        match = False
                        break
                if match:
                    filtered_results.append(item)
            results = filtered_results
        
        # 应用限制
        if limit:
            results = results[:limit]
        
        self.logger.debug(f"查询 {table_name}，返回 {len(results)} 条数据")
        return results
    
    def get_table_stats(self, table_name: str) -> Dict[str, Any]:
        """
        获取表统计信息
        
        Args:
            table_name: 表名
            
        Returns:
            统计信息
        """
        if self.sqlite_storage:
            return self.sqlite_storage.get_table_stats(table_name)
        
        # 内存存储模式
        if table_name not in self.storage:
            return {'count': 0, 'tables': list(self.storage.keys())}
        
        return {
            'table_name': table_name,
            'count': len(self.storage[table_name]),
            'latest_insert': self.storage[table_name][-1].get('_insert_time') if self.storage[table_name] else None
        }

