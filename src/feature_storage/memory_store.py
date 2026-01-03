"""内存存储实现（用于 Demo 模式）"""
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
from loguru import logger
import threading


class MemoryStore:
    """内存存储实现
    
    用于 Demo 模式，替代 Redis，支持 TTL
    """
    
    def __init__(self):
        """初始化内存存储"""
        self._store: Dict[str, Any] = {}
        self._ttl_store: Dict[str, datetime] = {}
        self._lock = threading.RLock()
        self.logger = logger.bind(component="MemoryStore")
        self.logger.info("内存存储初始化完成（Demo 模式）")
    
    def _cleanup_expired(self):
        """清理过期键"""
        now = datetime.now()
        expired_keys = [
            key for key, expire_time in self._ttl_store.items()
            if expire_time < now
        ]
        for key in expired_keys:
            if key in self._store:
                del self._store[key]
            del self._ttl_store[key]
    
    def get(self, key: str) -> Optional[Any]:
        """
        获取值
        
        Args:
            key: 键名
            
        Returns:
            值，如果不存在或已过期则返回 None
        """
        with self._lock:
            self._cleanup_expired()
            
            if key in self._store:
                # 检查是否过期
                if key in self._ttl_store:
                    if self._ttl_store[key] < datetime.now():
                        # 已过期，删除
                        del self._store[key]
                        del self._ttl_store[key]
                        return None
                
                return self._store[key]
            return None
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """
        设置值
        
        Args:
            key: 键名
            value: 值
            ttl: 过期时间（秒），None 表示永不过期
            
        Returns:
            是否设置成功
        """
        try:
            with self._lock:
                self._store[key] = value
                
                if ttl:
                    expire_time = datetime.now() + timedelta(seconds=ttl)
                    self._ttl_store[key] = expire_time
                elif key in self._ttl_store:
                    # 如果之前有 TTL，现在设置为永不过期，则删除 TTL 记录
                    del self._ttl_store[key]
                
                return True
        except Exception as e:
            self.logger.error(f"设置键失败: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """
        删除键
        
        Args:
            key: 键名
            
        Returns:
            是否删除成功
        """
        with self._lock:
            deleted = False
            if key in self._store:
                del self._store[key]
                deleted = True
            if key in self._ttl_store:
                del self._ttl_store[key]
            return deleted
    
    def exists(self, key: str) -> bool:
        """
        检查键是否存在
        
        Args:
            key: 键名
            
        Returns:
            是否存在且未过期
        """
        with self._lock:
            self._cleanup_expired()
            return key in self._store
    
    def clear(self):
        """清空所有数据"""
        with self._lock:
            self._store.clear()
            self._ttl_store.clear()
            self.logger.info("内存存储已清空")
    
    def get_stats(self) -> Dict[str, Any]:
        """获取存储统计信息"""
        with self._lock:
            self._cleanup_expired()
            return {
                'total_keys': len(self._store),
                'keys_with_ttl': len(self._ttl_store),
                'keys_without_ttl': len(self._store) - len(self._ttl_store)
            }

