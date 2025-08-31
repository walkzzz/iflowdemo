"""魔塔平台适配器"""

from typing import Dict, Any
from .base import PlatformAdapter


class ModelscopeAdapter(PlatformAdapter):
    """魔塔平台适配器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化魔塔平台适配器"""
        super().__init__(config)
    
    def publish(self, package_path: str) -> bool:
        """发布到魔塔平台"""
        print(f"正在发布到魔塔平台: {package_path}")
        # TODO: 实现实际的发布逻辑
        return True
    
    def generate_config(self) -> Dict[str, Any]:
        """生成魔塔平台配置文件"""
        modelscope_config = {
            "name": self.config.get("name"),
            "version": self.config.get("version"),
            "runtime": self.config.get("runtime"),
            "entry": self.config.get("entry"),
            "type": self.config.get("type", "hosted"),
            "category": self.config.get("category", "productivity")
        }
        return modelscope_config
    
    def validate_config(self) -> bool:
        """验证魔塔平台配置"""
        # 检查必需的配置项
        required_keys = ['name', 'version', 'runtime', 'entry']
        for key in required_keys:
            if key not in self.config:
                raise ValueError(f"魔塔平台配置缺少必需项: {key}")
        
        # 验证 type 有效性
        valid_types = ['hosted', 'container']
        if self.config.get('type') not in valid_types:
            raise ValueError(f"魔塔平台不支持的类型: {self.config.get('type')}")
        
        return True
    
    @property
    def name(self) -> str:
        """平台名称"""
        return "modelscope"