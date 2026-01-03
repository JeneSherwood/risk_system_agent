"""规则引擎核心"""
from typing import Dict, List, Any, Optional
from loguru import logger
from .dsl import RuleDSL
from .execution import RuleExecutor


class RuleEngine:
    """规则引擎核心"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化规则引擎
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.executor = RuleExecutor(config)
        self.rule_repository: Dict[str, Dict[str, Any]] = {}
        self.logger = logger.bind(component="RuleEngine")
    
    def add_rule(self, rule_definition: Dict[str, Any]) -> bool:
        """
        添加规则
        
        Args:
            rule_definition: 规则定义
            
        Returns:
            是否添加成功
        """
        try:
            rule = RuleDSL.parse_rule(rule_definition)
            rule_id = rule['id']
            
            if not rule_id:
                self.logger.error("规则ID不能为空")
                return False
            
            self.rule_repository[rule_id] = rule
            self._reload_rules()
            
            self.logger.info(f"添加规则: {rule_id}")
            return True
        except Exception as e:
            self.logger.error(f"添加规则失败: {e}")
            return False
    
    def remove_rule(self, rule_id: str) -> bool:
        """删除规则"""
        if rule_id in self.rule_repository:
            del self.rule_repository[rule_id]
            self._reload_rules()
            self.logger.info(f"删除规则: {rule_id}")
            return True
        return False
    
    def update_rule(self, rule_definition: Dict[str, Any]) -> bool:
        """更新规则"""
        rule = RuleDSL.parse_rule(rule_definition)
        rule_id = rule['id']
        
        if rule_id not in self.rule_repository:
            return False
        
        self.rule_repository[rule_id] = rule
        self._reload_rules()
        self.logger.info(f"更新规则: {rule_id}")
        return True
    
    def evaluate(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        评估规则
        
        Args:
            context: 上下文数据
            
        Returns:
            匹配的规则结果列表
        """
        return self.executor.execute(context)
    
    def _reload_rules(self):
        """重新加载规则"""
        rules = list(self.rule_repository.values())
        self.executor.load_rules(rules)

