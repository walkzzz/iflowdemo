"""打包管理器"""

from typing import Dict, Any, List
from .base import Packager
from .wheel import WheelPackager
from .sdist import SdistPackager


class PackagerManager:
    """打包管理器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化打包管理器"""
        self.config = config
        self.packagers = {}
        self._init_packagers()
    
    def _init_packagers(self) -> None:
        """初始化打包器"""
        packaging_config = self.config.get('packaging', {})
        
        # 初始化wheel打包器
        if packaging_config.get('wheel', {}).get('enable', True):
            self.packagers['wheel'] = WheelPackager(packaging_config.get('wheel', {}))
        
        # 初始化源码打包器
        if packaging_config.get('sdist', {}).get('enable', True):
            self.packagers['sdist'] = SdistPackager(packaging_config.get('sdist', {}))
    
    def get_packager(self, packager_name: str) -> Packager:
        """获取指定的打包器"""
        packager = self.packagers.get(packager_name)
        if packager is None:
            raise ValueError(f"未找到打包器: {packager_name}")
        return packager
    
    def get_all_packagers(self) -> List[Packager]:
        """获取所有启用的打包器"""
        return list(self.packagers.values())
    
    def validate_all_environments(self) -> bool:
        """验证所有打包环境"""
        for packager in self.packagers.values():
            if not packager.validate_environment():
                raise RuntimeError(f"{packager.name}打包环境验证失败")
        return True