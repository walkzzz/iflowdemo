"""环境变量密钥管理器实现"""

import os
from typing import Dict, Any
from .base import SecretManager


class EnvSecretManager(SecretManager):
    """环境变量密钥管理器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化环境变量密钥管理器"""
        super().__init__(config)
        self.env_file = config.get('env_file', '.env')
    
    def store(self, key: str, value: str) -> bool:
        """存储密钥到环境变量文件"""
        # 读取现有的环境变量文件
        env_vars = {}
        if os.path.exists(self.env_file):
            with open(self.env_file, 'r') as f:
                for line in f:
                    if '=' in line and not line.strip().startswith('#'):
                        k, v = line.strip().split('=', 1)
                        env_vars[k] = v
        
        # 更新或添加新的密钥
        env_vars[key] = value
        
        # 写回文件
        with open(self.env_file, 'w') as f:
            for k, v in env_vars.items():
                f.write(f"{k}={v}\n")
        
        return True
    
    def retrieve(self, key: str) -> str:
        """从环境变量获取密钥"""
        # 首先尝试从环境变量中获取
        value = os.environ.get(key)
        if value is not None:
            return value
        
        # 如果环境变量中没有，尝试从.env文件中获取
        if os.path.exists(self.env_file):
            with open(self.env_file, 'r') as f:
                for line in f:
                    if '=' in line and not line.strip().startswith('#'):
                        k, v = line.strip().split('=', 1)
                        if k == key:
                            return v
        
        # 如果都找不到，抛出异常
        raise KeyError(f"密钥 '{key}' 未找到")
    
    def delete(self, key: str) -> bool:
        """从环境变量文件中删除密钥"""
        if not os.path.exists(self.env_file):
            return False
        
        # 读取现有的环境变量
        env_vars = {}
        with open(self.env_file, 'r') as f:
            for line in f:
                if '=' in line and not line.strip().startswith('#'):
                    k, v = line.strip().split('=', 1)
                    env_vars[k] = v
        
        # 删除指定的密钥
        if key in env_vars:
            del env_vars[key]
            
            # 写回文件
            with open(self.env_file, 'w') as f:
                for k, v in env_vars.items():
                    f.write(f"{k}={v}\n")
            
            return True
        
        return False
    
    def list_keys(self) -> list:
        """列出所有密钥名称"""
        keys = []
        
        # 获取环境变量中的键
        keys.extend(list(os.environ.keys()))
        
        # 获取.env文件中的键
        if os.path.exists(self.env_file):
            with open(self.env_file, 'r') as f:
                for line in f:
                    if '=' in line and not line.strip().startswith('#'):
                        k, _ = line.strip().split('=', 1)
                        if k not in keys:
                            keys.append(k)
        
        return keys
    
    @property
    def name(self) -> str:
        """密钥管理器名称"""
        return "env"