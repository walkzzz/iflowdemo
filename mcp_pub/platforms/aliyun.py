"""阿里云百炼平台适配器"""

from typing import Dict, Any
from .base import PlatformAdapter


class AliyunAdapter(PlatformAdapter):
    """阿里云百炼平台适配器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化阿里云百炼平台适配器"""
        super().__init__(config)
    
    def publish(self, package_path: str) -> bool:
        """发布到阿里云百炼平台"""
        print(f"正在发布到阿里云百炼平台: {package_path}")
        # TODO: 实现实际的发布逻辑
        return True
    
    def generate_config(self) -> Dict[str, Any]:
        """生成阿里云百炼平台配置文件"""
        aliyun_config = {
            "name": self.config.get("name"),
            "version": self.config.get("version"),
            "runtime": self.config.get("runtime"),
            "entry": self.config.get("entry"),
            "region": self.config.get("region", "cn-hangzhou"),
            "memory": self.config.get("memory", 512),
            "timeout": self.config.get("timeout", 60)
        }
        return aliyun_config
    
    def validate_config(self) -> bool:
        """验证阿里云百炼平台配置"""
        # 检查必需的配置项
        required_keys = ['name', 'version', 'runtime', 'entry']
        for key in required_keys:
            if key not in self.config:
                raise ValueError(f"阿里云百炼平台配置缺少必需项: {key}")
        
        return True
    
    @property
    def name(self) -> str:
        """平台名称"""
        return "aliyun"