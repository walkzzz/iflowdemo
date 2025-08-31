"""GitHub Actions CI实现"""

import os
from typing import Dict, Any
from .base import CIManager


class GitHubActionsManager(CIManager):
    """GitHub Actions CI管理器"""
    
    def __init__(self, config: Dict[str, Any]):
        """初始化GitHub Actions管理器"""
        super().__init__(config)
    
    def setup(self, project_dir: str) -> bool:
        """设置GitHub Actions CI/CD环境"""
        # 创建.github/workflows目录
        workflows_dir = os.path.join(project_dir, '.github', 'workflows')
        os.makedirs(workflows_dir, exist_ok=True)
        
        # 生成默认的CI工作流文件
        workflow_content = self._generate_workflow_content()
        workflow_file = os.path.join(workflows_dir, 'ci.yml')
        
        with open(workflow_file, 'w') as f:
            f.write(workflow_content)
        
        return True
    
    def _generate_workflow_content(self) -> str:
        """生成工作流文件内容"""
        return """
name: CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, '3.10', '3.11']

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -e .[dev]
    
    - name: Run tests
      run: |
        pytest
        
    - name: Run linting
      run: |
        flake8 .
""".lstrip()
    
    def validate_config(self) -> bool:
        """验证GitHub Actions配置"""
        # GitHub Actions配置相对简单，主要是检查必需项
        return True
    
    @property
    def name(self) -> str:
        """CI管理器名称"""
        return "github"