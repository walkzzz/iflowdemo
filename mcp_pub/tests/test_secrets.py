"""密钥管理模块测试"""

import os
import tempfile
import pytest
from mcp_pub.secrets.base import SecretManager
from mcp_pub.secrets.env import EnvSecretManager


class TestSecrets:
    """密钥管理模块测试类"""
    
    def setup_method(self):
        """测试前准备"""
        # 创建临时目录
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)
    
    def teardown_method(self):
        """测试后清理"""
        os.chdir(self.original_cwd)
        self.temp_dir.cleanup()
    
    def test_env_secret_manager(self):
        """测试环境变量密钥管理器"""
        config = {'env_file': '.env'}
        manager = EnvSecretManager(config)
        
        # 测试属性
        assert manager.name == "env"
        
        # 测试存储密钥
        assert manager.store("TEST_KEY", "test_value") is True
        
        # 测试获取密钥
        assert manager.retrieve("TEST_KEY") == "test_value"
        
        # 测试列出密钥
        keys = manager.list_keys()
        assert "TEST_KEY" in keys
        
        # 测试删除密钥
        assert manager.delete("TEST_KEY") is True
        
        # 删除后应该找不到密钥
        with pytest.raises(KeyError):
            manager.retrieve("TEST_KEY")