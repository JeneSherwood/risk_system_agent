"""规则执行器"""
from typing import Dict, List, Any, Optional
from loguru import logger
from .evaluator import RuleEvaluator


class RuleExecutor:
    """规则执行器"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化执行器
        
        Args:
            config: 配置字典
        """
        self.config = config or {}
        self.evaluator = RuleEvaluator(config)
        self.logger = logger.bind(component="RuleExecutor")
        self.rules: List[Dict[str, Any]] = []
    
    def load_rules(self, rules: List[Dict[str, Any]]):
        """加载规则"""
        self.rules = rules
        self.logger.info(f"加载了 {len(rules)} 条规则")
    
    def execute(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        执行规则评估
        
        Args:
            context: 上下文数据
            
        Returns:
            匹配的规则结果列表
        """
        results = []
        
        # 按优先级排序
        sorted_rules = sorted(self.rules, key=lambda r: r.get('priority', 0), reverse=True)
        
        for rule in sorted_rules:
            result = self.evaluator.evaluate_rule(rule, context)
            if result['matched']:
                results.append(result)
        
        self.logger.debug(f"规则执行完成，匹配 {len(results)} 条规则")
        return results
    
    def execute_first_match(self, context: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        执行规则，返回第一个匹配的结果
        
        Args:
            context: 上下文数据
            
        Returns:
            第一个匹配的规则结果
        """
        results = self.execute(context)
        return results[0] if results else None

