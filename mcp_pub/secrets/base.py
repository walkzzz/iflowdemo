"""密钥管理模块基类和接口定义"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class SecretManager(ABC):
    """密钥管理器基类"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化密钥管理器"""
        self.config = config
    
    @abstractmethod
    def store(self, key: str, value: str) -> bool:
        """存储密钥"""
        pass
    
    @abstractmethod
    def retrieve(self, key: str) -> str:
        """获取密钥"""
        pass
    
    @abstractmethod
    def delete(self, key: str) -> bool:
        """删除密钥"""
        pass
    
    @abstractmethod
    def list_keys(self) -> list:
        """列出所有密钥名称"""
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """密钥管理器名称"""
        pass