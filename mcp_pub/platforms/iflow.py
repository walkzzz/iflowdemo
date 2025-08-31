"""iflow平台适配器"""

from typing import Dict, Any
from .base import PlatformAdapter


class IflowAdapter(PlatformAdapter):
    """iflow平台适配器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化iflow平台适配器"""
        super().__init__(config)
    
    def publish(self, package_path: str) -> bool:
        """发布到iflow平台"""
        print(f"正在发布到iflow平台: {package_path}")
        # TODO: 实现实际的发布逻辑
        return True
    
    def generate_config(self) -> Dict[str, Any]:
        """生成iflow平台配置文件"""
        iflow_config = {
            "name": self.config.get("name"),
            "version": self.config.get("version"),
            "runtime": self.config.get("runtime"),
            "entry": self.config.get("entry"),
            "registry": self.config.get("registry", "npm")
        }
        return iflow_config
    
    def validate_config(self) -> bool:
        """验证iflow平台配置"""
        # 检查必需的配置项
        required_keys = ['name', 'version', 'runtime', 'entry']
        for key in required_keys:
            if key not in self.config:
                raise ValueError(f"iflow平台配置缺少必需项: {key}")
        
        return True
    
    @property
    def name(self) -> str:
        """平台名称"""
        return "iflow"