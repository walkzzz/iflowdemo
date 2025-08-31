"""源码打包器实现"""

import os
import subprocess
import sys
from typing import Dict, Any
from .base import Packager


class SdistPackager(Packager):
    """源码打包器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化源码打包器"""
        super().__init__(config)
    
    def package(self, source_dir: str) -> str:
        """打包项目为源码分发格式"""
        # 切换到源码目录
        original_dir = os.getcwd()
        os.chdir(source_dir)
        
        try:
            # 构建源码分发包
            result = subprocess.run([
                sys.executable, "-m", "build", "--sdist"
            ], capture_output=True, text=True, check=True)
            
            # 查找生成的源码分发文件
            dist_dir = os.path.join(source_dir, "dist")
            if not os.path.exists(dist_dir):
                raise RuntimeError("未找到dist目录")
            
            sdist_files = [f for f in os.listdir(dist_dir) if f.endswith(".tar.gz")]
            if not sdist_files:
                raise RuntimeError("未生成源码分发文件")
            
            sdist_path = os.path.join(dist_dir, sdist_files[0])
            return sdist_path
        
        finally:
            # 恢复原始工作目录
            os.chdir(original_dir)
    
    def validate_environment(self) -> bool:
        """验证打包环境"""
        try:
            # 检查build工具是否可用
            subprocess.run([sys.executable, "-m", "build", "--version"], 
                          capture_output=True, check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    @property
    def name(self) -> str:
        """打包器名称"""
        return "sdist"