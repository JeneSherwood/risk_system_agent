"""Redis客户端"""
from typing import Dict, Any, Optional
import json
from loguru import logger
from config import is_demo_mode
from .memory_store import MemoryStore

try:
    import redis
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False
    logger.warning("redis库未安装，将使用内存存储模拟")


class RedisClient:
    """Redis客户端
    
    支持 Demo 模式，自动回退到内存存储
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化Redis客户端
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.logger = logger.bind(component="RedisClient")
        self.demo_mode = is_demo_mode()
        
        # Demo 模式或 Redis 不可用时使用内存存储
        if self.demo_mode or not REDIS_AVAILABLE:
            self.client = None
            self.memory_store = MemoryStore()
            if self.demo_mode:
                self.logger.info("Demo 模式：使用内存存储")
            else:
                self.logger.info("使用内存存储（Redis未安装）")
        else:
            # 尝试连接 Redis
            try:
                self.client = redis.Redis(
                    host=config.get('host', 'localhost'),
                    port=config.get('port', 6379),
                    db=config.get('db', 0),
                    password=config.get('password'),
                    decode_responses=config.get('decode_responses', True)
                )
                # 测试连接
                self.client.ping()
                self.memory_store = None
                self.logger.info("Redis连接成功")
            except Exception as e:
                self.logger.warning(f"Redis连接失败，使用内存存储: {e}")
                self.client = None
                self.memory_store = MemoryStore()
    
    def get(self, key: str) -> Optional[Any]:
        """
        获取值
        
        Args:
            key: 键名
            
        Returns:
            值，如果不存在则返回 None
        """
        if self.client:
            try:
                value = self.client.get(key)
                if value:
                    return json.loads(value)
                return None
            except Exception as e:
                self.logger.error(f"Redis获取失败: {e}")
                return None
        else:
            return self.memory_store.get(key)
    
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
            if self.client:
                json_value = json.dumps(value)
                if ttl:
                    return self.client.setex(key, ttl, json_value)
                else:
                    return self.client.set(key, json_value)
            else:
                return self.memory_store.set(key, value, ttl)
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
        if self.client:
            return bool(self.client.delete(key))
        else:
            return self.memory_store.delete(key)
    
    def exists(self, key: str) -> bool:
        """
        检查键是否存在
        
        Args:
            key: 键名
            
        Returns:
            是否存在
        """
        if self.client:
            return bool(self.client.exists(key))
        else:
            return self.memory_store.exists(key)

