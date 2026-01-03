"""数据采集调度器"""
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from loguru import logger
from .base_collector import BaseCollector
from .internal_collector import InternalCollector
from .external_collector import ExternalCollector


class DataCollectionScheduler:
    """数据采集调度器
    
    负责调度和管理多个数据采集器的执行
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化调度器
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.collectors: Dict[str, BaseCollector] = {}
        self.logger = logger.bind(component="DataCollectionScheduler")
        self._initialize_collectors()
    
    def _initialize_collectors(self):
        """初始化采集器"""
        # 初始化内部数据采集器
        internal_sources = self.config.get('internal_sources', [
            'transactions', 'customers', 'accounts', 'approvals'
        ])
        
        for source in internal_sources:
            collector = InternalCollector(source, self.config)
            self.collectors[f'internal_{source}'] = collector
        
        # 初始化外部数据采集器
        external_sources = self.config.get('external_sources', [
            'credit_bureau', 'third_party_credit', 'government_data', 'device_fingerprint'
        ])
        
        for source in external_sources:
            collector = ExternalCollector(source, self.config)
            self.collectors[f'external_{source}'] = collector
        
        self.logger.info(f"初始化了 {len(self.collectors)} 个数据采集器")
    
    def collect_all(self, start_time: Optional[datetime] = None, 
                    end_time: Optional[datetime] = None) -> Dict[str, List[Dict[str, Any]]]:
        """
        采集所有数据源
        
        Args:
            start_time: 开始时间
            end_time: 结束时间
            
        Returns:
            各数据源采集结果字典
        """
        self.logger.info("开始采集所有数据源")
        results = {}
        
        for name, collector in self.collectors.items():
            try:
                data = collector.collect(start_time, end_time)
                results[name] = data
                self.logger.info(f"{name} 采集完成，共 {len(data)} 条数据")
            except Exception as e:
                self.logger.error(f"{name} 采集失败: {e}")
                results[name] = []
        
        return results
    
    def collect_by_source(self, source_name: str, 
                         start_time: Optional[datetime] = None,
                         end_time: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """
        采集指定数据源
        
        Args:
            source_name: 数据源名称
            start_time: 开始时间
            end_time: 结束时间
            
        Returns:
            采集到的数据列表
        """
        if source_name not in self.collectors:
            self.logger.warning(f"未找到数据源: {source_name}")
            return []
        
        collector = self.collectors[source_name]
        return collector.collect(start_time, end_time)
    
    def schedule_collection(self, interval_seconds: int = 60):
        """
        定时采集（MVP版本，实际应该使用定时任务框架）
        
        Args:
            interval_seconds: 采集间隔（秒）
        """
        self.logger.info(f"启动定时采集，间隔: {interval_seconds}秒")
        # MVP实现：仅记录日志
        # 实际实现应使用APScheduler或Celery等定时任务框架
        self.logger.info("定时采集功能需要在生产环境中使用定时任务框架实现")

