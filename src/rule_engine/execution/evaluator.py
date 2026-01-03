"""规则评估器"""
from typing import Dict, List, Any, Optional
from loguru import logger
from ..dsl import RuleDSL


class RuleEvaluator:
    """规则评估器"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化评估器
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.logger = logger.bind(component="RuleEvaluator")
    
    def evaluate_rule(self, rule: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """
        评估规则
        
        Args:
            rule: 规则定义
            context: 上下文数据
            
        Returns:
            评估结果
        """
        if not rule.get('enabled', True):
            return {
                'rule_id': rule.get('id'),
                'matched': False,
                'reason': 'rule_disabled'
            }
        
        conditions = rule.get('conditions', [])
        
        # 评估所有条件（AND逻辑）
        all_matched = True
        for condition in conditions:
            matched = RuleDSL.evaluate_condition(condition, context)
            if not matched:
                all_matched = False
                break
        
        return {
            'rule_id': rule.get('id'),
            'rule_name': rule.get('name'),
            'matched': all_matched,
            'action': rule.get('action') if all_matched else None,
            'priority': rule.get('priority', 0)
        }

