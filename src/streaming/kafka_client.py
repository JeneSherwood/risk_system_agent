"""Kafka客户端"""
from typing import Dict, List, Any, Optional, Callable
from loguru import logger
from config import is_demo_mode
from .memory_queue import MemoryQueue

try:
    from kafka import KafkaProducer, KafkaConsumer
    KAFKA_AVAILABLE = True
except ImportError:
    KAFKA_AVAILABLE = False
    logger.warning("kafka-python库未安装，将使用内存队列模拟")


class KafkaClient:
    """Kafka客户端
    
    支持 Demo 模式，自动回退到内存队列
    生产环境应使用kafka-python或confluent-kafka
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化Kafka客户端
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.bootstrap_servers = config.get('bootstrap_servers', 'localhost:9092')
        self.consumer_group = config.get('consumer_group', 'risk_system_group')
        self.logger = logger.bind(component="KafkaClient")
        self.demo_mode = is_demo_mode()
        
        # Demo 模式或 Kafka 不可用时使用内存队列
        if self.demo_mode or not KAFKA_AVAILABLE:
            self.producer = None
            self.consumer = None
            self.memory_queue = MemoryQueue()
            if self.demo_mode:
                self.logger.info("Demo 模式：使用内存队列")
            else:
                self.logger.info("使用内存队列（Kafka未安装）")
        else:
            # 尝试连接 Kafka（这里简化处理，实际应该创建 producer 和 consumer）
            try:
                # 这里可以尝试连接 Kafka，如果失败则回退到内存队列
                self.producer = None  # 实际应该创建 KafkaProducer
                self.consumer = None  # 实际应该创建 KafkaConsumer
                self.memory_queue = None
                self.logger.info("Kafka客户端初始化（需要实际实现）")
                # 暂时回退到内存队列
                self.memory_queue = MemoryQueue()
                self.producer = None
                self.consumer = None
            except Exception as e:
                self.logger.warning(f"Kafka连接失败，使用内存队列: {e}")
                self.producer = None
                self.consumer = None
                self.memory_queue = MemoryQueue()
    
    def produce(self, topic: str, message: Dict[str, Any], key: Optional[str] = None):
        """
        生产消息
        
        Args:
            topic: 主题
            message: 消息内容
            key: 消息键（可选）
        """
        if self.producer:
            # 实际 Kafka 生产（需要实现）
            try:
                # self.producer.send(topic, value=message, key=key)
                pass
            except Exception as e:
                self.logger.error(f"Kafka生产消息失败: {e}")
        else:
            # 使用内存队列
            self.memory_queue.produce_sync(topic, message, key)
    
    def consume(self, topics: List[str], callback: Callable[[Dict[str, Any]], None],
                timeout: Optional[float] = None):
        """
        消费消息
        
        Args:
            topics: 主题列表
            callback: 消息处理回调函数
            timeout: 超时时间（秒）
        """
        self.logger.info(f"开始消费主题: {topics}")
        
        if self.consumer:
            # 实际 Kafka 消费（需要实现）
            try:
                # for message in self.consumer:
                #     callback(message.value)
                pass
            except Exception as e:
                self.logger.error(f"Kafka消费消息失败: {e}")
        else:
            # 使用内存队列
            for topic in topics:
                while True:
                    message = self.memory_queue.consume_sync(topic, timeout=0.1)
                    if message is None:
                        break
                    try:
                        callback(message)
                    except Exception as e:
                        self.logger.error(f"处理消息失败: {e}")
    
    def get_topic_stats(self, topic: str) -> Dict[str, Any]:
        """
        获取主题统计信息
        
        Args:
            topic: 主题
            
        Returns:
            统计信息
        """
        if self.memory_queue:
            return self.memory_queue.get_topic_stats(topic)
        else:
            # Kafka 统计（需要实现）
            return {'topic': topic, 'pending_messages': 0}

