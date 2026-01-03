"""数据质量监控器"""
from typing import Dict, List, Any, Optional
from loguru import logger
from .completeness_checker import CompletenessChecker
from .accuracy_checker import AccuracyChecker


class QualityMonitor:
    """数据质量监控器
    
    监控数据完整性、准确性、及时性、一致性
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化质量监控器
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.completeness_checker = CompletenessChecker(config)
        self.accuracy_checker = AccuracyChecker(config)
        self.logger = logger.bind(component="QualityMonitor")
        self.quality_metrics: Dict[str, Dict[str, Any]] = {}
    
    def check_data_quality(self, data: Dict[str, Any], 
                          data_type: str = 'default') -> Dict[str, Any]:
        """
        检查数据质量
        
        Args:
            data: 待检查的数据
            data_type: 数据类型
            
        Returns:
            质量检查结果
        """
        results = {
            'completeness': self.completeness_checker.check(data),
            'accuracy': self.accuracy_checker.check(data),
            'overall_score': 0.0
        }
        
        # 计算总体质量分数
        results['overall_score'] = (
            results['completeness']['score'] * 0.4 +
            results['accuracy']['score'] * 0.6
        )
        
        # 记录质量指标
        if data_type not in self.quality_metrics:
            self.quality_metrics[data_type] = {
                'total_checks': 0,
                'passed_checks': 0,
                'avg_score': 0.0
            }
        
        metrics = self.quality_metrics[data_type]
        metrics['total_checks'] += 1
        if results['overall_score'] >= 0.8:
            metrics['passed_checks'] += 1
        
        # 更新平均分数
        metrics['avg_score'] = (
            (metrics['avg_score'] * (metrics['total_checks'] - 1) + results['overall_score']) /
            metrics['total_checks']
        )
        
        self.logger.debug(f"数据质量检查完成，分数: {results['overall_score']:.2f}")
        return results
    
    def get_quality_metrics(self, data_type: Optional[str] = None) -> Dict[str, Any]:
        """获取质量指标"""
        if data_type:
            return self.quality_metrics.get(data_type, {})
        return self.quality_metrics

