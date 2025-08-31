"""核心发布流程协调器"""

import os
from typing import Dict, Any
from ..config import Config
from ..platforms.manager import PlatformManager
from ..packaging.manager import PackagerManager
from ..secrets.env import EnvSecretManager
from ..cicd.github import GitHubActionsManager


class Publisher:
    """核心发布流程协调器"""
    
    def __init__(self, config_path: str | None = None):
        """初始化发布协调器"""
        config = Config(config_path) if config_path else Config()
        if config is None:
            raise ValueError("配置初始化失败")
        self.config = config
        self.platform_manager = PlatformManager(self.config.config)
        self.packager_manager = PackagerManager(self.config.config)
        # 初始化secret_manager和ci_manager为具体实例
        self.secret_manager = EnvSecretManager({})
        self.ci_manager = GitHubActionsManager({})
    
    def setup_environment(self) -> bool:
        """设置发布环境"""
        # 验证打包环境
        try:
            self.packager_manager.validate_all_environments()
        except RuntimeError as e:
            raise RuntimeError(f"打包环境验证失败: {e}")
        
        # 验证平台配置
        try:
            self.platform_manager.validate_all_configs()
        except ValueError as e:
            raise RuntimeError(f"平台配置验证失败: {e}")
        
        return True
    
    def package_project(self, source_dir: str = ".") -> Dict[str, str]:
        """打包项目"""
        packages = {}
        
        # 获取所有启用的打包器
        packagers = self.packager_manager.get_all_packagers()
        
        # 使用每个打包器打包项目
        for packager in packagers:
            try:
                package_path = packager.package(source_dir)
                packages[packager.name] = package_path
                print(f"{packager.name} 包已生成: {package_path}")
            except Exception as e:
                print(f"{packager.name} 打包失败: {e}")
        
        return packages
    
    def publish_to_platforms(self, packages: Dict[str, str]) -> Dict[str, bool]:
        """发布到各平台"""
        results = {}
        
        # 获取所有启用的平台适配器
        adapters = self.platform_manager.get_all_adapters()
        
        # 发布到每个平台
        for adapter in adapters:
            try:
                # 选择合适的包进行发布
                package_path = self._select_package_for_platform(adapter.name, packages)
                if package_path:
                    result = adapter.publish(package_path)
                    results[adapter.name] = result
                    print(f"已发布到 {adapter.name} 平台: {result}")
                else:
                    results[adapter.name] = False
                    print(f"未找到适合 {adapter.name} 平台的包")
            except Exception as e:
                results[adapter.name] = False
                print(f"发布到 {adapter.name} 平台失败: {e}")
        
        return results
    
    def _select_package_for_platform(self, platform_name: str, packages: Dict[str, str]) -> str:
        """为平台选择合适的包"""
        # 根据平台选择合适的包类型
        # 例如，Python包通常使用wheel格式
        if platform_name in ['modelscope', 'aliyun', 'iflow']:
            package = packages.get('wheel', packages.get('sdist'))
            if package is None:
                raise ValueError(f"未找到适用于 {platform_name} 平台的包")
            return package
        
        # 默认返回第一个可用的包
        package = next(iter(packages.values()), None)
        if package is None:
            raise ValueError("未找到可用的包")
        return package
    
    def setup_ci_cd(self, project_dir: str = ".") -> bool:
        """设置CI/CD环境"""
        # TODO: 实现CI/CD环境设置
        print("CI/CD环境设置功能待实现")
        return True