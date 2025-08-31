# DESIGN_开发文档.md

## 整体架构图
```mermaid
graph TD
    A[mcp-pub CLI] --> B{配置解析}
    B --> C[多平台适配层]
    B --> D[统一打包模块]
    B --> E[密钥与CI/CD管理]
    C --> F[魔塔适配器]
    C --> G[阿里云百炼适配器]
    C --> H[iflow适配器]
    D --> I[Python打包]
    D --> J[Node.js打包]
    E --> K[GitHub Actions生成]
    E --> L[密钥配置管理]
```

## 分层设计和核心组件

### 1. CLI 层
- 命令解析与执行
- 用户交互界面

### 2. 配置管理层
- `mcp-pub.yaml` 配置文件解析
- 运行时参数处理

### 3. 核心业务层
- 多平台适配层
- 统一打包模块
- 密钥与 CI/CD 管理模块

### 4. 适配器层
- 魔塔平台适配器
- 阿里云百炼平台适配器
- iflow 平台适配器

### 5. 工具层
- 打包工具接口
- 文件操作工具
- 网络请求工具

## 模块依赖关系图
```mermaid
graph LR
    A[mcp-pub] --> B[配置管理]
    A --> C[CLI解析]
    B --> D[多平台适配]
    B --> E[打包模块]
    B --> F[CI/CD管理]
    D --> G[魔塔适配器]
    D --> H[百炼适配器]
    D --> I[iflow适配器]
    E --> J[Python打包]
    E --> K[Node打包]
    F --> L[GitHub Actions]
    F --> M[密钥管理]
```

## 接口契约定义

### CLI 接口
- `mcp-pub init`: 初始化项目配置
- `mcp-pub release`: 发布项目到各平台
- `mcp-pub login`: 配置平台密钥

### 配置文件接口
- `mcp-pub.yaml`: 项目配置文件
  - name: 项目名称
  - version: 版本号
  - runtime: 运行时环境
  - entry: 入口文件
  - targets: 目标平台配置

### 平台适配器接口
- `publish(config)`: 发布到平台
- `generate_config()`: 生成平台配置文件
- `validate_config()`: 验证配置有效性

## 数据流向图
```mermaid
graph LR
    A[开发者本地] --> B[mcp-pub CLI]
    B --> C{配置解析}
    C --> D[打包模块]
    C --> E[平台适配]
    D --> F[生成产物]
    E --> G[调用平台API]
    F --> H[各平台]
    G --> H
```

## 异常处理策略
1. 配置文件错误：提示用户修正配置
2. 打包失败：显示详细错误信息
3. 平台API调用失败：重试机制 + 错误日志
4. 网络异常：断点续传 + 重试机制
5. 密钥无效：引导用户重新配置