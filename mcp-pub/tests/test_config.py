"""配置模块测试"""

import os
import tempfile
import yaml
import pytest
from mcp_pub.config import Config


class TestConfig:
    """配置模块测试类"""
    
    def test_generate_default_config(self):
        """测试生成默认配置"""
        config = Config()
        default_config = config.generate_default_config()
        
        # 检查必需的配置项
        assert 'name' in default_config
        assert 'version' in default_config
        assert 'runtime' in default_config
        assert 'entry' in default_config
        assert 'targets' in default_config
        
        # 检查默认值
        assert default_config['name'] == 'my-awesome-mcp'
        assert default_config['version'] == '0.1.0'
        assert default_config['runtime'] == 'python3.10'
        assert default_config['entry'] == 'server.py'
    
    def test_load_and_save_config(self):
        """测试配置加载和保存"""
        # 创建临时配置文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
            config_path = f.name
            test_config = {
                'name': 'test-mcp',
                'version': '1.0.0',
                'runtime': 'python3.9',
                'entry': 'main.py'
            }
            yaml.dump(test_config, f)
        
        try:
            # 加载配置
            config = Config(config_path)
            assert config.get('name') == 'test-mcp'
            assert config.get('version') == '1.0.0'
            assert config.get('runtime') == 'python3.9'
            assert config.get('entry') == 'main.py'
            
            # 修改配置并保存
            config.set('version', '2.0.0')
            config.save()
            
            # 重新加载并验证
            config2 = Config(config_path)
            assert config2.get('version') == '2.0.0'
        finally:
            # 清理临时文件
            os.unlink(config_path)
    
    def test_config_validation(self):
        """测试配置验证"""
        # 创建有效配置
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
            config_path = f.name
            valid_config = {
                'name': 'test-mcp',
                'version': '1.0.0',
                'runtime': 'python3.10',
                'entry': 'main.py'
            }
            yaml.dump(valid_config, f)
        
        try:
            config = Config(config_path)
            # 验证应通过
            assert config.validate() is True
        finally:
            os.unlink(config_path)
        
        # 创建无效配置（缺少必需项）
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
            config_path = f.name
            invalid_config = {
                'name': 'test-mcp',
                'version': '1.0.0'
                # 缺少 runtime 和 entry
            }
            yaml.dump(invalid_config, f)
        
        try:
            config = Config(config_path)
            # 验证应失败
            with pytest.raises(ValueError, match="缺少必需的配置项"):
                config.validate()
        finally:
            os.unlink(config_path)
        
        # 创建无效配置（不支持的runtime）
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
            config_path = f.name
            invalid_config = {
                'name': 'test-mcp',
                'version': '1.0.0',
                'runtime': 'python2.7',  # 不支持的runtime
                'entry': 'main.py'
            }
            yaml.dump(invalid_config, f)
        
        try:
            config = Config(config_path)
            # 验证应失败
            with pytest.raises(ValueError, match="不支持的运行时环境"):
                config.validate()
        finally:
            os.unlink(config_path)