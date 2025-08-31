"""CI/CD管理模块基类和接口定义"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class CIManager(ABC):
    """CI管理器基类"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化CI管理器"""
        self.config = config
    
    @abstractmethod
    def setup(self, project_dir: str) -> bool:
        """设置CI/CD环境"""
        pass
    
    @abstractmethod
    def validate_config(self) -> bool:
        """验证CI/CD配置"""
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """CI管理器名称"""
        pass