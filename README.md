# mcp-pub

一站式MCP Server发布工具，支持发布到魔塔社区、阿里云百炼平台和iflow生态。

## 功能特性

- 一条命令发布MCP Server到多个平台
- 支持魔塔社区、阿里云百炼平台和iflow生态
- 可配置的发布流程
- 支持多种打包格式
- 自动化CI/CD配置生成
- 安全的密钥管理

## 快速开始

### 安装

```bash
pip install mcp-pub
```

### 使用

1. 初始化配置文件：
   ```bash
   mcp-pub init
   ```

2. 编辑生成的 `mcp-pub.yaml` 配置文件，设置项目信息和平台密钥

3. 发布项目：
   ```bash
   mcp-pub release
   ```

### 配置文件示例

```yaml
# mcp-pub.yaml
project:
  name: "my-mcp-server"
  version: "1.0.0"
  description: "我的MCP Server"
  entry: "main.py"

packaging:
  wheel:
    enable: true
  sdist:
    enable: true

targets:
  modelscope:
    enable: true
    type: "hosted"
    category: "productivity"
  aliyun:
    enable: true
    region: "cn-hangzhou"
    memory: 512
    timeout: 60
  iflow:
    enable: true
    registry: "npm"

secrets:
  env_file: ".env"
```

## 开发指南

### 本地开发

```bash
# 克隆项目
git clone https://github.com/mcp-pub/mcp-pub.git
cd mcp-pub

# 创建虚拟环境并激活
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -e .
```

### 运行测试

```bash
pytest
```

## 项目结构

```
mcp-pub/
├── mcp_pub/          # 源代码目录
│   ├── __init__.py
│   ├── __main__.py   # 可执行脚本
│   ├── cli.py        # 命令行接口
│   ├── config.py     # 配置管理
│   ├── platforms/    # 平台适配器
│   ├── packaging/    # 打包模块
│   ├── secrets/      # 密钥管理
│   ├── cicd/         # CI/CD管理
│   └── core/         # 核心发布流程
├── tests/            # 测试代码
├── docs/             # 文档
└── pyproject.toml    # 项目配置
```

## 许可证

MIT