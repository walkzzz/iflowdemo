"""配置文件解析模块"""

import yaml
import os
from typing import Dict, Any


class Config:
    """配置管理类"""
    
    def __init__(self, config_path: str = "mcp-pub.yaml"):
        """初始化配置管理器"""
        self.config_path = config_path
        self.config = {}
        self.load_config()
    
    def load_config(self) -> None:
        """加载配置文件"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f) or {}
        else:
            self.config = {}
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """设置配置项"""
        self.config[key] = value
    
    def validate(self) -> bool:
        """验证配置文件"""
        # 检查必需的配置项
        required_keys = ['name', 'version', 'runtime', 'entry']
        for key in required_keys:
            if key not in self.config:
                raise ValueError(f"缺少必需的配置项: {key}")
        
        # 验证 runtime 有效性
        valid_runtimes = ['python3.8', 'python3.9', 'python3.10', 'python3.11', 'nodejs16', 'nodejs18']
        if self.config.get('runtime') not in valid_runtimes:
            raise ValueError(f"不支持的运行时环境: {self.config.get('runtime')}")
        
        return True
    
    def save(self) -> None:
        """保存配置文件"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(self.config, f, default_flow_style=False, allow_unicode=True)
    
    def generate_default_config(self) -> Dict[str, Any]:
        """生成默认配置"""
        return {
            'name': 'my-awesome-mcp',
            'version': '0.1.0',
            'runtime': 'python3.10',
            'entry': 'server.py',
            'targets': {
                'modelscope': {
                    'enable': True,
                    'type': 'hosted',
                    'category': 'productivity'
                },
                'aliyun': {
                    'enable': True,
                    'region': 'cn-hangzhou',
                    'memory': 512,
                    'timeout': 60
                },
                'iflow': {
                    'enable': True,
                    'registry': 'npm'
                }
            }
        }