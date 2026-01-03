"""业务指标监控"""
from typing import Dict, List, Any, Optional
from datetime import datetime
from loguru import logger


class BusinessMonitor:
    """业务指标监控器"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化业务监控器
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.logger = logger.bind(component="BusinessMonitor")
        self.metrics: Dict[str, Any] = {
            'transaction_count': 0,
            'risk_intercept_count': 0,
            'false_positive_count': 0,
            'false_negative_count': 0,
            'start_time': datetime.now().isoformat()
        }
    
    def record_transaction(self):
        """记录交易"""
        self.metrics['transaction_count'] += 1
    
    def record_risk_intercept(self):
        """记录风险拦截"""
        self.metrics['risk_intercept_count'] += 1
    
    def record_false_positive(self):
        """记录误报"""
        self.metrics['false_positive_count'] += 1
    
    def record_false_negative(self):
        """记录漏报"""
        self.metrics['false_negative_count'] += 1
    
    def get_metrics(self) -> Dict[str, Any]:
        """获取指标"""
        tx_count = self.metrics['transaction_count']
        intercept_count = self.metrics['risk_intercept_count']
        fp_count = self.metrics['false_positive_count']
        fn_count = self.metrics['false_negative_count']
        
        return {
            **self.metrics,
            'intercept_rate': intercept_count / tx_count if tx_count > 0 else 0.0,
            'false_positive_rate': fp_count / tx_count if tx_count > 0 else 0.0,
            'false_negative_rate': fn_count / tx_count if tx_count > 0 else 0.0
        }
    
    def check_alerts(self) -> List[Dict[str, Any]]:
        """检查告警"""
        alerts = []
        metrics = self.get_metrics()
        
        thresholds = self.config.get('alert_thresholds', {})
        
        # 检查误报率
        fp_rate = metrics.get('false_positive_rate', 0)
        if fp_rate > thresholds.get('max_false_positive_rate', 0.1):
            alerts.append({
                'level': 'warning',
                'metric': 'false_positive_rate',
                'value': fp_rate,
                'threshold': thresholds.get('max_false_positive_rate', 0.1),
                'message': f'误报率过高: {fp_rate:.2%}'
            })
        
        # 检查漏报率
        fn_rate = metrics.get('false_negative_rate', 0)
        if fn_rate > thresholds.get('max_false_negative_rate', 0.05):
            alerts.append({
                'level': 'critical',
                'metric': 'false_negative_rate',
                'value': fn_rate,
                'threshold': thresholds.get('max_false_negative_rate', 0.05),
                'message': f'漏报率过高: {fn_rate:.2%}'
            })
        
        return alerts

