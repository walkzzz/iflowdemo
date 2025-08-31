"""平台适配器管理器"""

from typing import Dict, Any, List
from .base import PlatformAdapter
from .modelscope import ModelscopeAdapter
from .aliyun import AliyunAdapter
from .iflow import IflowAdapter


class PlatformManager:
    """平台适配器管理器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化平台管理器"""
        self.config = config
        self.adapters = {}
        self._init_adapters()
    
    def _init_adapters(self) -> None:
        """初始化平台适配器"""
        targets = self.config.get('targets', {})
        
        # 初始化魔塔适配器
        if targets.get('modelscope', {}).get('enable', False):
            self.adapters['modelscope'] = ModelscopeAdapter(targets['modelscope'])
        
        # 初始化阿里云百炼适配器
        if targets.get('aliyun', {}).get('enable', False):
            self.adapters['aliyun'] = AliyunAdapter(targets['aliyun'])
        
        # 初始化iflow适配器
        if targets.get('iflow', {}).get('enable', False):
            self.adapters['iflow'] = IflowAdapter(targets['iflow'])
    
    def get_adapter(self, platform_name: str) -> PlatformAdapter:
        """获取指定平台的适配器"""
        adapter = self.adapters.get(platform_name)
        if adapter is None:
            raise ValueError(f"未找到平台适配器: {platform_name}")
        return adapter
    
    def get_all_adapters(self) -> List[PlatformAdapter]:
        """获取所有启用的平台适配器"""
        return list(self.adapters.values())
    
    def validate_all_configs(self) -> bool:
        """验证所有平台配置"""
        for adapter in self.adapters.values():
            try:
                adapter.validate_config()
            except ValueError as e:
                raise ValueError(f"{adapter.name}平台配置验证失败: {e}")
        return True