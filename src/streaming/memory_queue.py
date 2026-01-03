"""内存队列实现（用于 Demo 模式）"""
import asyncio
from typing import Dict, List, Any, Optional
from datetime import datetime
from loguru import logger
import threading


class MemoryQueue:
    """内存队列实现
    
    用于 Demo 模式，替代 Kafka，支持异步操作
    """
    
    def __init__(self):
        """初始化内存队列"""
        self._queues: Dict[str, asyncio.Queue] = {}
        self._lock = threading.RLock()
        self.logger = logger.bind(component="MemoryQueue")
        self.logger.info("内存队列初始化完成（Demo 模式）")
    
    def _get_queue(self, topic: str) -> asyncio.Queue:
        """获取或创建队列"""
        with self._lock:
            if topic not in self._queues:
                self._queues[topic] = asyncio.Queue()
            return self._queues[topic]
    
    async def produce(self, topic: str, message: Dict[str, Any], key: Optional[str] = None):
        """
        生产消息（异步）
        
        Args:
            topic: 主题
            message: 消息内容
            key: 消息键（可选）
        """
        queue = self._get_queue(topic)
        message_with_meta = {
            'key': key,
            'value': message,
            'timestamp': datetime.now().isoformat()
        }
        await queue.put(message_with_meta)
        self.logger.debug(f"生产消息到主题 {topic}: {message.get('id', 'N/A')}")
    
    def produce_sync(self, topic: str, message: Dict[str, Any], key: Optional[str] = None):
        """
        生产消息（同步）
        
        Args:
            topic: 主题
            message: 消息内容
            key: 消息键（可选）
        """
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        
        loop.run_until_complete(self.produce(topic, message, key))
    
    async def consume(self, topic: str, timeout: Optional[float] = None) -> Optional[Dict[str, Any]]:
        """
        消费单条消息（异步）
        
        Args:
            topic: 主题
            timeout: 超时时间（秒）
            
        Returns:
            消息内容，如果超时则返回 None
        """
        queue = self._get_queue(topic)
        try:
            message = await asyncio.wait_for(queue.get(), timeout=timeout)
            return message['value']
        except asyncio.TimeoutError:
            return None
    
    def consume_sync(self, topic: str, timeout: Optional[float] = None) -> Optional[Dict[str, Any]]:
        """
        消费单条消息（同步）
        
        Args:
            topic: 主题
            timeout: 超时时间（秒）
            
        Returns:
            消息内容，如果超时则返回 None
        """
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        
        return loop.run_until_complete(self.consume(topic, timeout))
    
    async def consume_batch(self, topic: str, max_messages: int = 10, 
                           timeout: Optional[float] = None) -> List[Dict[str, Any]]:
        """
        批量消费消息（异步）
        
        Args:
            topic: 主题
            max_messages: 最大消息数
            timeout: 超时时间（秒）
            
        Returns:
            消息列表
        """
        messages = []
        queue = self._get_queue(topic)
        
        try:
            for _ in range(max_messages):
                try:
                    message = await asyncio.wait_for(queue.get(), timeout=timeout)
                    messages.append(message['value'])
                except asyncio.TimeoutError:
                    break
        except Exception as e:
            self.logger.error(f"批量消费消息失败: {e}")
        
        return messages
    
    def get_topic_stats(self, topic: str) -> Dict[str, Any]:
        """
        获取主题统计信息
        
        Args:
            topic: 主题
            
        Returns:
            统计信息
        """
        with self._lock:
            if topic not in self._queues:
                return {'topic': topic, 'pending_messages': 0}
            
            queue = self._queues[topic]
            return {
                'topic': topic,
                'pending_messages': queue.qsize()
            }
    
    def clear_topic(self, topic: str):
        """清空主题的所有消息"""
        with self._lock:
            if topic in self._queues:
                queue = self._queues[topic]
                while not queue.empty():
                    try:
                        queue.get_nowait()
                    except asyncio.QueueEmpty:
                        break
                self.logger.info(f"已清空主题 {topic} 的消息")

