"""CI/CD管理模块测试"""

import os
import tempfile
import pytest
from mcp_pub.cicd.base import CIManager
from mcp_pub.cicd.github import GitHubActionsManager


class TestCICD:
    """CI/CD管理模块测试类"""
    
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
    
    def test_github_actions_manager(self):
        """测试GitHub Actions管理器"""
        config = {}
        manager = GitHubActionsManager(config)
        
        # 测试属性
        assert manager.name == "github"
        
        # 测试设置CI/CD环境
        assert manager.setup(self.temp_dir.name) is True
        
        # 验证工作流文件是否创建
        workflow_file = os.path.join(self.temp_dir.name, '.github', 'workflows', 'ci.yml')
        assert os.path.exists(workflow_file)
        
        # 验证配置验证
        assert manager.validate_config() is True