"""交易特征提取器"""
from typing import Dict, Any, List
from datetime import datetime
from ...base_feature import BaseFeature


class TransactionFeatureExtractor(BaseFeature):
    """交易特征提取器"""
    
    def extract(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取交易特征"""
        transactions = data.get('transactions', [])
        
        if not transactions:
            return {
                'transaction_count': 0,
                'total_amount': 0.0,
                'avg_amount': 0.0,
                'max_amount': 0.0,
                'min_amount': 0.0
            }
        
        amounts = [t.get('amount', 0) for t in transactions if isinstance(t.get('amount'), (int, float))]
        
        return {
            'transaction_count': len(transactions),
            'total_amount': sum(amounts),
            'avg_amount': sum(amounts) / len(amounts) if amounts else 0.0,
            'max_amount': max(amounts) if amounts else 0.0,
            'min_amount': min(amounts) if amounts else 0.0
        }

