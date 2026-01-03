"""流处理器"""
from typing import Dict, List, Any, Optional, Callable
from loguru import logger
from .kafka_client import KafkaClient


class StreamProcessor:
    """流处理器
    
    负责处理实时数据流
    """
    
    def __init__(self, kafka_client: Optional[KafkaClient] = None,
                 config: Optional[Dict[str, Any]] = None):
        """
        初始化流处理器
        
        Args:
            kafka_client: Kafka客户端
            config: 配置字典
        """
        self.config = config or {}
        self.kafka_client = kafka_client or KafkaClient(config.get('kafka', {}))
        self.logger = logger.bind(component="StreamProcessor")
        self.processors: Dict[str, Callable] = {}
    
    def register_processor(self, topic: str, processor: Callable[[Dict[str, Any]], Dict[str, Any]]):
        """
        注册处理器
        
        Args:
            topic: 主题
            processor: 处理函数
        """
        self.processors[topic] = processor
        self.logger.info(f"注册处理器: {topic}")
    
    def process_message(self, message: Dict[str, Any], topic: str) -> Optional[Dict[str, Any]]:
        """
        处理单条消息
        
        Args:
            message: 消息内容
            topic: 主题
            
        Returns:
            处理结果
        """
        if topic not in self.processors:
            self.logger.warning(f"未找到主题 {topic} 的处理器")
            return None
        
        try:
            processor = self.processors[topic]
            result = processor(message)
            self.logger.debug(f"处理消息成功: {message.get('id', 'N/A')}")
            return result
        except Exception as e:
            self.logger.error(f"处理消息失败: {e}")
            return None
    
    def start_streaming(self, topics: List[str]):
        """
        启动流处理
        
        Args:
            topics: 主题列表
        """
        self.logger.info(f"启动流处理，主题: {topics}")
        
        def message_handler(message: Dict[str, Any]):
            """消息处理回调"""
            # 确定消息来源主题（MVP实现：从消息中获取）
            topic = message.get('_topic', topics[0] if topics else 'default')
            self.process_message(message, topic)
        
        # 开始消费消息
        self.kafka_client.consume(topics, message_handler)

