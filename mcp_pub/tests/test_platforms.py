"""平台适配器测试"""

import pytest
from mcp_pub.platforms.base import PlatformAdapter
from mcp_pub.platforms.modelscope import ModelscopeAdapter
from mcp_pub.platforms.aliyun import AliyunAdapter
from mcp_pub.platforms.iflow import IflowAdapter
from mcp_pub.platforms.manager import PlatformManager


class TestPlatformAdapters:
    """平台适配器测试类"""
    
    def test_modelscope_adapter(self):
        """测试魔塔平台适配器"""
        config = {
            'name': 'test-mcp',
            'version': '1.0.0',
            'runtime': 'python3.10',
            'entry': 'main.py',
            'type': 'hosted',
            'category': 'productivity'
        }
        
        adapter = ModelscopeAdapter(config)
        
        # 测试属性
        assert adapter.name == "modelscope"
        
        # 测试配置生成
        generated_config = adapter.generate_config()
        assert generated_config['name'] == 'test-mcp'
        assert generated_config['type'] == 'hosted'
        
        # 测试配置验证
        assert adapter.validate_config() is True
        
        # 测试发布功能
        result = adapter.publish("test-package.whl")
        assert result is True
    
    def test_aliyun_adapter(self):
        """测试阿里云百炼平台适配器"""
        config = {
            'name': 'test-mcp',
            'version': '1.0.0',
            'runtime': 'python3.10',
            'entry': 'main.py',
            'region': 'cn-hangzhou',
            'memory': 512,
            'timeout': 60
        }
        
        adapter = AliyunAdapter(config)
        
        # 测试属性
        assert adapter.name == "aliyun"
        
        # 测试配置生成
        generated_config = adapter.generate_config()
        assert generated_config['name'] == 'test-mcp'
        assert generated_config['region'] == 'cn-hangzhou'
        
        # 测试配置验证
        assert adapter.validate_config() is True
        
        # 测试发布功能
        result = adapter.publish("test-package.whl")
        assert result is True
    
    def test_iflow_adapter(self):
        """测试iflow平台适配器"""
        config = {
            'name': 'test-mcp',
            'version': '1.0.0',
            'runtime': 'python3.10',
            'entry': 'main.py',
            'registry': 'npm'
        }
        
        adapter = IflowAdapter(config)
        
        # 测试属性
        assert adapter.name == "iflow"
        
        # 测试配置生成
        generated_config = adapter.generate_config()
        assert generated_config['name'] == 'test-mcp'
        assert generated_config['registry'] == 'npm'
        
        # 测试配置验证
        assert adapter.validate_config() is True
        
        # 测试发布功能
        result = adapter.publish("test-package.whl")
        assert result is True
    
    def test_platform_manager(self):
        """测试平台管理器"""
        config = {
            'targets': {
                'modelscope': {
                    'enable': True,
                    'name': 'test-mcp',
                    'version': '1.0.0',
                    'runtime': 'python3.10',
                    'entry': 'main.py',
                    'type': 'hosted',
                    'category': 'productivity'
                },
                'aliyun': {
                    'enable': True,
                    'name': 'test-mcp',
                    'version': '1.0.0',
                    'runtime': 'python3.10',
                    'entry': 'main.py',
                    'region': 'cn-hangzhou',
                    'memory': 512,
                    'timeout': 60
                },
                'iflow': {
                    'enable': True,
                    'name': 'test-mcp',
                    'version': '1.0.0',
                    'runtime': 'python3.10',
                    'entry': 'main.py',
                    'registry': 'npm'
                }
            }
        }
        
        manager = PlatformManager(config)
        
        # 测试适配器初始化
        assert len(manager.adapters) == 3
        assert 'modelscope' in manager.adapters
        assert 'aliyun' in manager.adapters
        assert 'iflow' in manager.adapters
        
        # 测试获取适配器
        modelscope_adapter = manager.get_adapter('modelscope')
        assert isinstance(modelscope_adapter, ModelscopeAdapter)
        
        # 测试获取所有适配器
        all_adapters = manager.get_all_adapters()
        assert len(all_adapters) == 3
        
        # 测试配置验证
        assert manager.validate_all_configs() is True