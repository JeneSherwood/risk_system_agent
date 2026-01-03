"""系统指标监控"""
from typing import Dict, List, Any, Optional
from datetime import datetime
import time
from loguru import logger


class SystemMonitor:
    """系统指标监控器"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化系统监控器
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.logger = logger.bind(component="SystemMonitor")
        self.metrics: Dict[str, Any] = {
            'request_count': 0,
            'total_response_time': 0.0,
            'error_count': 0,
            'start_time': datetime.now().isoformat()
        }
        self.response_times: List[float] = []
    
    def record_request(self, response_time: float, is_error: bool = False):
        """
        记录请求
        
        Args:
            response_time: 响应时间（秒）
            is_error: 是否错误
        """
        self.metrics['request_count'] += 1
        self.metrics['total_response_time'] += response_time
        self.response_times.append(response_time)
        
        # 只保留最近1000条记录
        if len(self.response_times) > 1000:
            self.response_times = self.response_times[-1000:]
        
        if is_error:
            self.metrics['error_count'] += 1
    
    def get_metrics(self) -> Dict[str, Any]:
        """获取指标"""
        request_count = self.metrics['request_count']
        total_time = self.metrics['total_response_time']
        error_count = self.metrics['error_count']
        
        avg_response_time = total_time / request_count if request_count > 0 else 0.0
        
        # 计算P99响应时间
        p99_response_time = 0.0
        if self.response_times:
            sorted_times = sorted(self.response_times)
            p99_index = int(len(sorted_times) * 0.99)
            p99_response_time = sorted_times[p99_index] if p99_index < len(sorted_times) else sorted_times[-1]
        
        return {
            **self.metrics,
            'avg_response_time': avg_response_time,
            'p99_response_time': p99_response_time,
            'error_rate': error_count / request_count if request_count > 0 else 0.0,
            'throughput': request_count / (time.time() - datetime.fromisoformat(self.metrics['start_time']).timestamp()) if request_count > 0 else 0.0
        }
    
    def check_alerts(self) -> List[Dict[str, Any]]:
        """检查告警"""
        alerts = []
        metrics = self.get_metrics()
        
        thresholds = self.config.get('alert_thresholds', {})
        
        # 检查响应时间
        avg_response_time = metrics.get('avg_response_time', 0)
        if avg_response_time > thresholds.get('max_response_time_ms', 100) / 1000.0:
            alerts.append({
                'level': 'warning',
                'metric': 'avg_response_time',
                'value': avg_response_time * 1000,  # 转换为毫秒
                'threshold': thresholds.get('max_response_time_ms', 100),
                'message': f'平均响应时间过高: {avg_response_time * 1000:.2f}ms'
            })
        
        # 检查错误率
        error_rate = metrics.get('error_rate', 0)
        if error_rate > thresholds.get('max_error_rate', 0.01):
            alerts.append({
                'level': 'critical',
                'metric': 'error_rate',
                'value': error_rate,
                'threshold': thresholds.get('max_error_rate', 0.01),
                'message': f'错误率过高: {error_rate:.2%}'
            })
        
        return alerts

