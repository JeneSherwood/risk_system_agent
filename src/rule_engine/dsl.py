"""规则定义语言（DSL）"""
from typing import Dict, Any, List, Optional
from enum import Enum
from loguru import logger


class Operator(Enum):
    """操作符"""
    EQ = "=="
    NE = "!="
    GT = ">"
    GE = ">="
    LT = "<"
    LE = "<="
    IN = "in"
    NOT_IN = "not_in"
    CONTAINS = "contains"


class RuleDSL:
    """规则定义语言"""
    
    @staticmethod
    def parse_rule(rule_definition: Dict[str, Any]) -> Dict[str, Any]:
        """
        解析规则定义
        
        Args:
            rule_definition: 规则定义字典
            
        Returns:
            解析后的规则
        """
        rule = {
            'id': rule_definition.get('id'),
            'name': rule_definition.get('name'),
            'conditions': rule_definition.get('conditions', []),
            'action': rule_definition.get('action', {}),
            'priority': rule_definition.get('priority', 0),
            'enabled': rule_definition.get('enabled', True)
        }
        
        return rule
    
    @staticmethod
    def evaluate_condition(condition: Dict[str, Any], context: Dict[str, Any]) -> bool:
        """
        评估条件
        
        Args:
            condition: 条件定义
            context: 上下文数据
            
        Returns:
            条件是否满足
        """
        field = condition.get('field')
        operator = condition.get('operator')
        value = condition.get('value')
        
        if field not in context:
            return False
        
        context_value = context[field]
        
        try:
            op = Operator(operator)
            
            if op == Operator.EQ:
                return context_value == value
            elif op == Operator.NE:
                return context_value != value
            elif op == Operator.GT:
                return context_value > value
            elif op == Operator.GE:
                return context_value >= value
            elif op == Operator.LT:
                return context_value < value
            elif op == Operator.LE:
                return context_value <= value
            elif op == Operator.IN:
                return context_value in value
            elif op == Operator.NOT_IN:
                return context_value not in value
            elif op == Operator.CONTAINS:
                return value in context_value if isinstance(context_value, (str, list)) else False
            else:
                return False
        except (ValueError, TypeError) as e:
            logger.warning(f"条件评估失败: {e}")
            return False

