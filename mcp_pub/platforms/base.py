"""平台适配器基类和接口定义"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class PlatformAdapter(ABC):
    """平台适配器基类"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化平台适配器"""
        self.config = config
    
    @abstractmethod
    def publish(self, package_path: str) -> bool:
        """发布到平台"""
        pass
    
    @abstractmethod
    def generate_config(self) -> Dict[str, Any]:
        """生成平台配置文件"""
        pass
    
    @abstractmethod
    def validate_config(self) -> bool:
        """验证平台配置"""
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """平台名称"""
        pass