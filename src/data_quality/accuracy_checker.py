"""准确性检查器"""
from typing import Dict, List, Any, Optional
from loguru import logger


class AccuracyChecker:
    """数据准确性检查器"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.validation_rules = config.get('validation_rules', {})
        self.logger = logger.bind(component="AccuracyChecker")
    
    def check(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        检查数据准确性
        
        Args:
            data: 待检查的数据
            
        Returns:
            检查结果
        """
        errors = []
        
        # 应用验证规则
        for field, rules in self.validation_rules.items():
            if field not in data:
                continue
            
            value = data[field]
            
            # 类型检查
            if 'type' in rules:
                expected_type = rules['type']
                if not isinstance(value, expected_type):
                    errors.append(f"{field}: 类型错误，期望 {expected_type}")
            
            # 范围检查
            if 'min' in rules and isinstance(value, (int, float)):
                if value < rules['min']:
                    errors.append(f"{field}: 值小于最小值 {rules['min']}")
            
            if 'max' in rules and isinstance(value, (int, float)):
                if value > rules['max']:
                    errors.append(f"{field}: 值大于最大值 {rules['max']}")
            
            # 格式检查
            if 'format' in rules and isinstance(value, str):
                import re
                if not re.match(rules['format'], value):
                    errors.append(f"{field}: 格式不符合要求")
        
        total_checks = len(self.validation_rules) if self.validation_rules else 1
        passed_checks = total_checks - len(errors)
        score = passed_checks / total_checks if total_checks > 0 else 1.0
        
        return {
            'score': score,
            'errors': errors,
            'status': 'passed' if score >= 0.8 else 'failed'
        }

