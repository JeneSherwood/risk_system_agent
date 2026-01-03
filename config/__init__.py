"""配置模块"""
import yaml
import os
from pathlib import Path
from typing import Dict, Any

_config: Dict[str, Any] = None


def is_demo_mode() -> bool:
    """
    检测是否启用 Demo 模式
    
    Returns:
        如果环境变量 DEMO_MODE 为 'true'、'1' 或 'yes'，返回 True
    """
    demo_mode = os.getenv('DEMO_MODE', '').lower()
    return demo_mode in ('true', '1', 'yes')


def load_config(config_path: str = None) -> Dict[str, Any]:
    """
    加载配置文件
    
    Args:
        config_path: 配置文件路径，默认为 config/config.yaml
        
    Returns:
        配置字典
    """
    global _config
    if _config is not None:
        return _config
    
    if config_path is None:
        config_path = Path(__file__).parent / "config.yaml"
    
    with open(config_path, 'r', encoding='utf-8') as f:
        _config = yaml.safe_load(f) or {}
    
    # 合并环境变量配置
    _merge_env_config(_config)
    
    return _config


def _merge_env_config(config: Dict[str, Any]):
    """合并环境变量到配置中"""
    # Demo 模式配置
    if 'demo_mode' not in config:
        config['demo_mode'] = {}
    
    config['demo_mode']['enabled'] = is_demo_mode()
    
    # 从环境变量读取其他配置
    if os.getenv('PORT'):
        config.setdefault('server', {})['port'] = int(os.getenv('PORT'))
    
    if os.getenv('LOG_LEVEL'):
        config.setdefault('logging', {})['level'] = os.getenv('LOG_LEVEL')
    
    if os.getenv('DATA_DIR'):
        config.setdefault('demo_mode', {})['data_dir'] = os.getenv('DATA_DIR')
    
    if os.getenv('LOG_DIR'):
        config.setdefault('logging', {})['file'] = os.path.join(
            os.getenv('LOG_DIR'), 'risk_system.log'
        )


def get_config(key: str, default: Any = None) -> Any:
    """
    获取配置项
    
    Args:
        key: 配置键，支持点号分隔的嵌套键（如 'redis.host'）
        default: 默认值
        
    Returns:
        配置值
    """
    config = load_config()
    keys = key.split('.')
    value = config
    for k in keys:
        if isinstance(value, dict) and k in value:
            value = value[k]
        else:
            return default
    return value

