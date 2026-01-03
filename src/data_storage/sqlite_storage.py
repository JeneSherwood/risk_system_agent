"""SQLite存储实现（用于 Demo 模式）"""
import sqlite3
import json
from typing import Dict, List, Any, Optional
from pathlib import Path
from datetime import datetime
from loguru import logger
from .base_storage import BaseStorage


class SQLiteStorage(BaseStorage):
    """SQLite存储实现
    
    用于 Demo 模式，替代 PostgreSQL
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化SQLite存储
        
        Args:
            config: 配置字典
        """
        super().__init__(config)
        
        # 获取数据库路径
        data_dir = config.get('data_dir', './data')
        Path(data_dir).mkdir(parents=True, exist_ok=True)
        
        db_path = config.get('db_path', f'{data_dir}/risk_system.db')
        self.db_path = db_path
        self.connection = None
        self._init_database()
        self.logger.info(f"SQLite存储初始化完成: {db_path}")
    
    def _init_database(self):
        """初始化数据库和表结构"""
        try:
            self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
            self.connection.row_factory = sqlite3.Row
            
            # 创建通用数据表（如果不存在）
            cursor = self.connection.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS data_store (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    table_name TEXT NOT NULL,
                    data_key TEXT,
                    data_value TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    UNIQUE(table_name, data_key)
                )
            ''')
            
            # 创建索引
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_table_name ON data_store(table_name)
            ''')
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_data_key ON data_store(table_name, data_key)
            ''')
            
            self.connection.commit()
            self.logger.info("数据库表结构初始化完成")
        except Exception as e:
            self.logger.error(f"初始化数据库失败: {e}")
            raise
    
    def _get_table_name(self, table_name: str) -> str:
        """获取安全的表名（防止SQL注入）"""
        # 只允许字母、数字和下划线
        return ''.join(c for c in table_name if c.isalnum() or c == '_')
    
    def save(self, data: Dict[str, Any], table_name: str) -> bool:
        """
        保存单条数据
        
        Args:
            data: 待保存的数据
            table_name: 表名
            
        Returns:
            是否保存成功
        """
        try:
            table_name = self._get_table_name(table_name)
            now = datetime.now().isoformat()
            
            # 使用 id 字段作为 key，如果没有则使用第一个字段
            data_key = str(data.get('id', data.get(list(data.keys())[0] if data else 'default')))
            data_value = json.dumps(data, ensure_ascii=False)
            
            cursor = self.connection.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO data_store 
                (table_name, data_key, data_value, created_at, updated_at)
                VALUES (?, ?, ?, 
                    COALESCE((SELECT created_at FROM data_store WHERE table_name = ? AND data_key = ?), ?),
                    ?)
            ''', (table_name, data_key, data_value, table_name, data_key, now, now))
            
            self.connection.commit()
            self.logger.debug(f"保存数据到 {table_name}: {data_key}")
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
        
        try:
            table_name = self._get_table_name(table_name)
            now = datetime.now().isoformat()
            cursor = self.connection.cursor()
            count = 0
            
            for data in data_list:
                data_key = str(data.get('id', data.get(list(data.keys())[0] if data else 'default')))
                data_value = json.dumps(data, ensure_ascii=False)
                
                cursor.execute('''
                    INSERT OR REPLACE INTO data_store 
                    (table_name, data_key, data_value, created_at, updated_at)
                    VALUES (?, ?, ?, 
                        COALESCE((SELECT created_at FROM data_store WHERE table_name = ? AND data_key = ?), ?),
                        ?)
                ''', (table_name, data_key, data_value, table_name, data_key, now, now))
                count += 1
            
            self.connection.commit()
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
        try:
            table_name = self._get_table_name(table_name)
            cursor = self.connection.cursor()
            
            # 构建查询
            query = 'SELECT data_value FROM data_store WHERE table_name = ?'
            params = [table_name]
            
            # 应用条件（简单匹配，需要改进）
            if conditions:
                # 这里需要从 JSON 中查询，SQLite 的 JSON 支持有限
                # 简化实现：先获取所有数据，然后在 Python 中过滤
                pass
            
            if limit:
                query += ' LIMIT ?'
                params.append(limit)
            
            cursor.execute(query, params)
            rows = cursor.fetchall()
            
            # 解析 JSON 数据
            results = []
            for row in rows:
                try:
                    data = json.loads(row['data_value'])
                    # 应用条件过滤
                    if conditions:
                        match = True
                        for key, value in conditions.items():
                            if data.get(key) != value:
                                match = False
                                break
                        if not match:
                            continue
                    results.append(data)
                except json.JSONDecodeError:
                    continue
            
            self.logger.debug(f"查询 {table_name}，返回 {len(results)} 条数据")
            return results
        except Exception as e:
            self.logger.error(f"查询数据失败: {e}")
            return []
    
    def get_table_stats(self, table_name: str) -> Dict[str, Any]:
        """
        获取表统计信息
        
        Args:
            table_name: 表名
            
        Returns:
            统计信息
        """
        try:
            table_name = self._get_table_name(table_name)
            cursor = self.connection.cursor()
            
            cursor.execute('''
                SELECT COUNT(*) as count, 
                       MAX(updated_at) as latest_update
                FROM data_store 
                WHERE table_name = ?
            ''', (table_name,))
            
            row = cursor.fetchone()
            return {
                'table_name': table_name,
                'count': row['count'] if row else 0,
                'latest_update': row['latest_update'] if row else None
            }
        except Exception as e:
            self.logger.error(f"获取表统计失败: {e}")
            return {'table_name': table_name, 'count': 0}
    
    def close(self):
        """关闭数据库连接"""
        if self.connection:
            self.connection.close()
            self.logger.info("SQLite连接已关闭")

