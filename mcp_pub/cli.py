#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""mcp-pub CLI 工具"""

import argparse
import sys
import os
from .config import Config
from .core.publisher import Publisher


def _handle_init(args):
    """处理 init 命令"""
    config = Config()
    config.config = config.generate_default_config()
    config.save()
    print("默认配置文件已生成")


def _handle_release(args):
    """处理 release 命令"""
    try:
        publisher = Publisher(args.config)
        
        # 设置发布环境
        publisher.setup_environment()
        
        # 打包项目
        packages = publisher.package_project()
        
        # 发布到各平台
        results = publisher.publish_to_platforms(packages)
        
        # 输出发布结果
        print("\n发布结果:")
        for platform, success in results.items():
            status = "成功" if success else "失败"
            print(f"  {platform}: {status}")
            
    except Exception as e:
        print(f"发布失败: {e}", file=sys.stderr)
        sys.exit(1)


def _handle_login(args):
    """处理 login 命令"""
    print("请手动配置密钥信息")
    # TODO: 实现密钥配置逻辑


def main(args=None):
    """主函数"""
    parser = argparse.ArgumentParser(description='mcp-pub - 一站式MCP Server发布工具')
    parser.add_argument('-v', '--version', action='version', version='%(prog)s 0.1.0')
    
    subparsers = parser.add_subparsers(help='可用命令', dest='command')
    
    # init 命令
    init_parser = subparsers.add_parser('init', help='初始化配置文件')
    init_parser.set_defaults(func=_handle_init)
    
    # release 命令
    release_parser = subparsers.add_parser('release', help='发布MCP Server')
    release_parser.add_argument('-c', '--config', help='配置文件路径')
    release_parser.set_defaults(func=_handle_release)
    
    # login 命令
    login_parser = subparsers.add_parser('login', help='配置平台密钥')
    login_parser.set_defaults(func=_handle_login)
    
    if args is None:
        args = sys.argv[1:]
    parsed_args = parser.parse_args(args)
    
    if hasattr(parsed_args, 'func'):
        parsed_args.func(parsed_args)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()