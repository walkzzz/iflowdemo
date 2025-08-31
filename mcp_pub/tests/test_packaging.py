"""打包模块测试"""

import os
import tempfile
import pytest
from mcp_pub.packaging.base import Packager
from mcp_pub.packaging.wheel import WheelPackager
from mcp_pub.packaging.sdist import SdistPackager
from mcp_pub.packaging.manager import PackagerManager


class TestPackaging:
    """打包模块测试类"""
    
    def setup_method(self):
        """测试前准备"""
        # 创建临时项目目录
        self.temp_dir = tempfile.TemporaryDirectory()
        self.project_dir = self.temp_dir.name
        
        # 创建简单的项目结构
        with open(os.path.join(self.project_dir, "pyproject.toml"), "w") as f:
            f.write("""
                [project]
                name = "test-package"
                version = "0.1.0"
                description = "A test package"
                
                [build-system]
                requires = ["setuptools", "wheel"]
                build-backend = "setuptools.build_meta"
            """)
        
        with open(os.path.join(self.project_dir, "README.md"), "w") as f:
            f.write("# Test Package")
        
        # 创建简单的Python模块
        with open(os.path.join(self.project_dir, "test_module.py"), "w") as f:
            f.write("""
                def hello():
                    return "Hello, World!"
            """)
    
    def teardown_method(self):
        """测试后清理"""
        self.temp_dir.cleanup()
    
    def test_wheel_packager(self):
        """测试wheel打包器"""
        config = {}
        packager = WheelPackager(config)
        
        # 测试属性
        assert packager.name == "wheel"
        
        # 测试环境验证（可能失败，因为没有安装build工具）
        # assert packager.validate_environment() is True
        
        # 注意：实际打包测试需要安装build工具，这里只测试对象创建
    
    def test_sdist_packager(self):
        """测试源码打包器"""
        config = {}
        packager = SdistPackager(config)
        
        # 测试属性
        assert packager.name == "sdist"
        
        # 测试环境验证（可能失败，因为没有安装build工具）
        # assert packager.validate_environment() is True
        
        # 注意：实际打包测试需要安装build工具，这里只测试对象创建
    
    def test_packager_manager(self):
        """测试打包管理器"""
        config = {
            'packaging': {
                'wheel': {
                    'enable': True
                },
                'sdist': {
                    'enable': True
                }
            }
        }
        
        manager = PackagerManager(config)
        
        # 测试打包器初始化
        assert len(manager.packagers) == 2
        assert 'wheel' in manager.packagers
        assert 'sdist' in manager.packagers
        
        # 测试获取打包器
        wheel_packager = manager.get_packager('wheel')
        assert isinstance(wheel_packager, WheelPackager)
        
        # 测试获取所有打包器
        all_packagers = manager.get_all_packagers()
        assert len(all_packagers) == 2