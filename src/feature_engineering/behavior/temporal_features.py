"""时间序列特征提取器"""
from typing import Dict, Any
from datetime import datetime, timedelta
from ...base_feature import BaseFeature


class TemporalFeatureExtractor(BaseFeature):
    """时间序列特征提取器"""
    
    def extract(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取时间序列特征"""
        transactions = data.get('transactions', [])
        
        if not transactions:
            return {
                'transactions_last_7d': 0,
                'transactions_last_30d': 0,
                'avg_daily_transactions': 0.0
            }
        
        now = datetime.now()
        last_7d = now - timedelta(days=7)
        last_30d = now - timedelta(days=30)
        
        count_7d = 0
        count_30d = 0
        
        for txn in transactions:
            txn_time_str = txn.get('timestamp')
            if not txn_time_str:
                continue
            
            try:
                if isinstance(txn_time_str, str):
                    txn_time = datetime.fromisoformat(txn_time_str.replace('Z', '+00:00'))
                else:
                    txn_time = txn_time_str
                
                if txn_time >= last_7d:
                    count_7d += 1
                if txn_time >= last_30d:
                    count_30d += 1
            except Exception:
                continue
        
        return {
            'transactions_last_7d': count_7d,
            'transactions_last_30d': count_30d,
            'avg_daily_transactions': count_30d / 30.0 if count_30d > 0 else 0.0
        }

