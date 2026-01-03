"""完整性检查器"""
from typing import Dict, List, Any, Optional
from loguru import logger


class CompletenessChecker:
    """数据完整性检查器"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.required_fields = config.get('required_fields', [])
        self.logger = logger.bind(component="CompletenessChecker")
    
    def check(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        检查数据完整性
        
        Args:
            data: 待检查的数据
            
        Returns:
            检查结果
        """
        if not isinstance(data, dict):
            return {
                'score': 0.0,
                'missing_fields': [],
                'status': 'failed'
            }
        
        missing_fields = []
        for field in self.required_fields:
            if field not in data or data[field] is None:
                missing_fields.append(field)
        
        total_fields = len(self.required_fields) if self.required_fields else len(data)
        present_fields = total_fields - len(missing_fields)
        score = present_fields / total_fields if total_fields > 0 else 0.0
        
        return {
            'score': score,
            'missing_fields': missing_fields,
            'status': 'passed' if score >= 0.8 else 'failed'
        }

