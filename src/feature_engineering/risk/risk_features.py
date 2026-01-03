"""风险特征提取器"""
from typing import Dict, Any
from ...base_feature import BaseFeature


class RiskFeatureExtractor(BaseFeature):
    """风险特征提取器"""
    
    def extract(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取风险特征"""
        # 历史逾期记录
        overdue_records = data.get('overdue_records', [])
        overdue_count = len(overdue_records)
        
        # 异常行为标记
        anomaly_flags = data.get('anomaly_flags', [])
        anomaly_count = len(anomaly_flags)
        
        # 风险评分历史
        risk_scores = data.get('risk_score_history', [])
        avg_risk_score = sum(risk_scores) / len(risk_scores) if risk_scores else 0.0
        latest_risk_score = risk_scores[-1] if risk_scores else 0.0
        
        return {
            'overdue_count': overdue_count,
            'anomaly_count': anomaly_count,
            'avg_risk_score': avg_risk_score,
            'latest_risk_score': latest_risk_score,
            'risk_score_trend': latest_risk_score - avg_risk_score if risk_scores else 0.0
        }

