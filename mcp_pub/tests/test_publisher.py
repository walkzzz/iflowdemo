"""核心发布流程测试"""

import os
import tempfile
import pytest
from mcp_pub.core.publisher import Publisher
from mcp_pub.config import Config


class TestPublisher:
    """核心发布流程测试类"""
    
    def setup_method(self):
        """测试前准备"""
        # 创建临时目录
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)
        
        # 创建简单的项目结构
        with open(os.path.join(self.temp_dir.name, "pyproject.toml"), "w") as f:
            f.write("""
                [project]
                name = "test-package"
                version = "0.1.0"
                description = "A test package"
                
                [build-system]
                requires = ["setuptools", "wheel"]
                build-backend = "setuptools.build_meta"
            """)
        
        with open(os.path.join(self.temp_dir.name, "README.md"), "w") as f:
            f.write("# Test Package")
        
        # 创建简单的Python模块
        with open(os.path.join(self.temp_dir.name, "test_module.py"), "w") as f:
            f.write("""
                def hello():
                    return "Hello, World!"
            """)
    
    def teardown_method(self):
        """测试后清理"""
        os.chdir(self.original_cwd)
        self.temp_dir.cleanup()
    
    def test_publisher_initialization(self):
        """测试发布协调器初始化"""
        # 测试默认初始化
        publisher = Publisher()
        assert isinstance(publisher.config, Config)
        assert publisher.platform_manager is not None
        assert publisher.packager_manager is not None
    
    def test_setup_environment(self):
        """测试环境设置"""
        # 创建一个带有空配置的发布器，避免环境验证
        publisher = Publisher()
        publisher.packager_manager.packagers = {}  # 清空打包器以跳过环境验证
        publisher.platform_manager.adapters = {}   # 清空平台适配器以跳过配置验证
        
        # 测试环境设置方法调用
        assert publisher.setup_environment() is True
    
    def test_select_package_for_platform(self):
        """测试为平台选择包"""
        publisher = Publisher()
        
        # 测试包选择逻辑
        packages = {
            'wheel': '/path/to/package.whl',
            'sdist': '/path/to/package.tar.gz'
        }
        
        # 测试魔塔平台选择wheel包
        selected = publisher._select_package_for_platform('modelscope', packages)
        assert selected == '/path/to/package.whl'
        
        # 测试阿里云平台选择wheel包
        selected = publisher._select_package_for_platform('aliyun', packages)
        assert selected == '/path/to/package.whl'
        
        # 测试只有sdist包的情况
        packages = {'sdist': '/path/to/package.tar.gz'}
        selected = publisher._select_package_for_platform('modelscope', packages)
        assert selected == '/path/to/package.tar.gz'