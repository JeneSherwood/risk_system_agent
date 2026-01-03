"""内部数据采集器"""
from typing import Dict, List, Any, Optional
from datetime import datetime
from .base_collector import BaseCollector
from loguru import logger


class InternalCollector(BaseCollector):
    """内部数据源采集器
    
    支持采集：
    - 交易记录
    - 客户基本信息
    - 账户行为数据
    - 历史审批记录
    """
    
    def __init__(self, source_name: str, config: Optional[Dict[str, Any]] = None):
        super().__init__(source_name, config)
        self.data_source = config.get('data_source', 'database')  # database, api, file
    
    def collect(self, start_time: Optional[datetime] = None, 
                end_time: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """
        采集内部数据
        
        Args:
            start_time: 开始时间
            end_time: 结束时间
            
        Returns:
            采集到的数据列表
        """
        self.logger.info(f"开始采集内部数据源: {self.source_name}")
        
        # MVP实现：模拟数据采集
        # 实际实现中应该连接数据库或API
        if self.source_name == 'transactions':
            return self._collect_transactions(start_time, end_time)
        elif self.source_name == 'customers':
            return self._collect_customers()
        elif self.source_name == 'accounts':
            return self._collect_accounts()
        elif self.source_name == 'approvals':
            return self._collect_approvals(start_time, end_time)
        else:
            self.logger.warning(f"未知的数据源类型: {self.source_name}")
            return []
    
    def _collect_transactions(self, start_time: Optional[datetime], 
                             end_time: Optional[datetime]) -> List[Dict[str, Any]]:
        """采集交易记录"""
        # MVP实现：返回模拟数据
        return [
            {
                'transaction_id': f'txn_{i}',
                'customer_id': f'cust_{i % 10}',
                'amount': 100.0 * (i + 1),
                'timestamp': datetime.now().isoformat(),
                'type': 'payment',
                'status': 'success'
            }
            for i in range(10)
        ]
    
    def _collect_customers(self) -> List[Dict[str, Any]]:
        """采集客户信息"""
        return [
            {
                'customer_id': f'cust_{i}',
                'name': f'Customer_{i}',
                'age': 25 + i,
                'income': 5000 + i * 1000,
                'credit_score': 600 + i * 10
            }
            for i in range(10)
        ]
    
    def _collect_accounts(self) -> List[Dict[str, Any]]:
        """采集账户行为数据"""
        return [
            {
                'account_id': f'acc_{i}',
                'customer_id': f'cust_{i % 10}',
                'login_count': 10 + i,
                'last_login': datetime.now().isoformat()
            }
            for i in range(10)
        ]
    
    def _collect_approvals(self, start_time: Optional[datetime], 
                          end_time: Optional[datetime]) -> List[Dict[str, Any]]:
        """采集历史审批记录"""
        return [
            {
                'approval_id': f'approval_{i}',
                'customer_id': f'cust_{i % 10}',
                'decision': 'approved' if i % 2 == 0 else 'rejected',
                'timestamp': datetime.now().isoformat(),
                'risk_score': 0.1 + (i % 10) * 0.05
            }
            for i in range(10)
        ]
    
    def validate(self, data: Dict[str, Any]) -> bool:
        """验证数据"""
        if not isinstance(data, dict):
            return False
        
        # 基础验证：检查必要字段
        required_fields = self.config.get('required_fields', [])
        for field in required_fields:
            if field not in data:
                self.logger.warning(f"缺少必要字段: {field}")
                return False
        
        return True

