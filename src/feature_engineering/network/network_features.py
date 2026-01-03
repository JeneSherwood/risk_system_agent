"""网络特征提取器"""
from typing import Dict, Any, List
try:
    import networkx as nx
    NETWORKX_AVAILABLE = True
except ImportError:
    NETWORKX_AVAILABLE = False
from ...base_feature import BaseFeature


class NetworkFeatureExtractor(BaseFeature):
    """关系网络特征提取器"""
    
    def extract(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取网络特征"""
        relationships = data.get('relationships', [])
        
        if not relationships or not NETWORKX_AVAILABLE:
            return {
                'network_size': 0,
                'connection_count': 0,
                'avg_connections': 0.0
            }
        
        # 构建图
        G = nx.Graph()
        for rel in relationships:
            source = rel.get('source')
            target = rel.get('target')
            if source and target:
                G.add_edge(source, target)
        
        if G.number_of_nodes() == 0:
            return {
                'network_size': 0,
                'connection_count': 0,
                'avg_connections': 0.0
            }
        
        # 计算特征
        return {
            'network_size': G.number_of_nodes(),
            'connection_count': G.number_of_edges(),
            'avg_connections': G.number_of_edges() * 2.0 / G.number_of_nodes() if G.number_of_nodes() > 0 else 0.0
        }

