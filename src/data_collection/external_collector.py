"""外部数据采集器"""
from typing import Dict, List, Any, Optional
from datetime import datetime
from .base_collector import BaseCollector
from loguru import logger


class ExternalCollector(BaseCollector):
    """外部数据源采集器
    
    支持采集：
    - 央行征信数据
    - 第三方征信机构数据
    - 政务大数据
    - 设备指纹数据
    """
    
    def __init__(self, source_name: str, config: Optional[Dict[str, Any]] = None):
        super().__init__(source_name, config)
        self.api_endpoint = config.get('api_endpoint', '')
        self.api_key = config.get('api_key', '')
    
    def collect(self, start_time: Optional[datetime] = None, 
                end_time: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """
        采集外部数据
        
        Args:
            start_time: 开始时间
            end_time: 结束时间
            
        Returns:
            采集到的数据列表
        """
        self.logger.info(f"开始采集外部数据源: {self.source_name}")
        
        # MVP实现：模拟外部API调用
        if self.source_name == 'credit_bureau':
            return self._collect_credit_bureau()
        elif self.source_name == 'third_party_credit':
            return self._collect_third_party_credit()
        elif self.source_name == 'government_data':
            return self._collect_government_data()
        elif self.source_name == 'device_fingerprint':
            return self._collect_device_fingerprint()
        else:
            self.logger.warning(f"未知的外部数据源类型: {self.source_name}")
            return []
    
    def _collect_credit_bureau(self) -> List[Dict[str, Any]]:
        """采集央行征信数据"""
        # MVP实现：返回模拟数据
        return [
            {
                'customer_id': f'cust_{i}',
                'credit_report_id': f'report_{i}',
                'overdue_count': i % 3,
                'credit_limit': 10000 + i * 1000,
                'used_amount': 5000 + i * 500,
                'query_timestamp': datetime.now().isoformat()
            }
            for i in range(10)
        ]
    
    def _collect_third_party_credit(self) -> List[Dict[str, Any]]:
        """采集第三方征信数据"""
        return [
            {
                'customer_id': f'cust_{i}',
                'provider': 'zhima' if i % 2 == 0 else 'baihang',
                'credit_score': 600 + i * 10,
                'risk_level': 'low' if i % 3 == 0 else 'medium',
                'query_timestamp': datetime.now().isoformat()
            }
            for i in range(10)
        ]
    
    def _collect_government_data(self) -> List[Dict[str, Any]]:
        """采集政务大数据"""
        return [
            {
                'customer_id': f'cust_{i}',
                'business_license': f'license_{i}',
                'tax_status': 'normal',
                'legal_status': 'active',
                'query_timestamp': datetime.now().isoformat()
            }
            for i in range(10)
        ]
    
    def _collect_device_fingerprint(self) -> List[Dict[str, Any]]:
        """采集设备指纹数据"""
        return [
            {
                'device_id': f'device_{i}',
                'customer_id': f'cust_{i % 10}',
                'device_type': 'mobile' if i % 2 == 0 else 'desktop',
                'browser': 'chrome',
                'ip_address': f'192.168.1.{i}',
                'timestamp': datetime.now().isoformat()
            }
            for i in range(10)
        ]
    
    def validate(self, data: Dict[str, Any]) -> bool:
        """验证数据"""
        if not isinstance(data, dict):
            return False
        
        # 检查数据完整性
        if 'customer_id' not in data:
            self.logger.warning("外部数据缺少customer_id字段")
            return False
        
        return True

