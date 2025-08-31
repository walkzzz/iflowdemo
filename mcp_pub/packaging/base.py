"""打包模块基类和接口定义"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class Packager(ABC):
    """打包器基类"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化打包器"""
        self.config = config
    
    @abstractmethod
    def package(self, source_dir: str) -> str:
        """打包项目"""
        pass
    
    @abstractmethod
    def validate_environment(self) -> bool:
        """验证打包环境"""
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """打包器名称"""
        pass