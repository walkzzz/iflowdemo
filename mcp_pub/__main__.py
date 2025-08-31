#!/usr/bin/env python3
"""mcp-pub CLI 可执行入口"""

from .cli import main
import sys

if __name__ == "__main__":
    main(sys.argv[1:])