"""
Common Tools Skill
通用工具集 - 提供常用的文件处理、文本分析等功能
"""

import os
from pathlib import Path
from typing import Optional


def hello(name: str = "World") -> str:
    """
    打招呼命令

    Args:
        name: 要问候的名字，默认为 "World"

    Returns:
        问候信息字符串
    """
    return f"你好，{name}！我是 Common Tools 技能，很高兴为你服务！"


def count_lines(filepath: str) -> str:
    """
    统计文件行数

    Args:
        filepath: 文件路径

    Returns:
        包含行数信息的字符串
    """
    try:
        path = Path(filepath)
        if not path.exists():
            return f"错误：文件 '{filepath}' 不存在"

        line_count = 0
        with open(path, 'r', encoding='utf-8') as f:
            for _ in f:
                line_count += 1

        return f"文件 '{filepath}' 共有 {line_count} 行"

    except Exception as e:
        return f"统计行数时出错: {e}"


def file_info(filepath: str) -> str:
    """
    获取文件信息

    Args:
        filepath: 文件路径

    Returns:
        包含文件详细信息的字符串
    """
    try:
        path = Path(filepath)

        if not path.exists():
            return f"错误：文件 '{filepath}' 不存在"

        stat = path.stat()
        info = [
            f"文件: {filepath}",
            f"大小: {stat.st_size} 字节 ({stat.st_size / 1024:.2f} KB)",
            f"创建时间: {stat.st_ctime}",
            f"修改时间: {stat.st_mtime}",
            f"访问时间: {stat.st_atime}",
            f"是否为目录: {'是' if path.is_dir() else '否'}",
            f"是否为文件: {'是' if path.is_file() else '否'}",
        ]

        if path.suffix:
            info.append(f"扩展名: {path.suffix}")

        return "\n".join(info)

    except Exception as e:
        return f"获取文件信息时出错: {e}"


def list_files(directory: str = ".") -> str:
    """
    列出目录下的文件

    Args:
        directory: 目录路径，默认为当前目录

    Returns:
        包含文件列表的字符串
    """
    try:
        path = Path(directory)

        if not path.exists():
            return f"错误：目录 '{directory}' 不存在"

        if not path.is_dir():
            return f"错误：'{directory}' 不是目录"

        items = sorted(path.iterdir(), key=lambda p: p.name)
        result = [f"目录 '{directory}' 下的内容："]

        for item in items:
            size = f"{item.stat().st_size} bytes" if item.is_file() else "<DIR>"
            result.append(f"  [{size:15s}] {item.name}")

        return "\n".join(result)

    except Exception as e:
        return f"列出文件时出错: {e}"


# 命令映射
COMMANDS = {
    "hello": hello,
    "count-lines": count_lines,
    "file-info": file_info,
    "list-files": list_files,
}


if __name__ == "__main__":
    # 测试代码
    print("=== Common Tools Skill 测试 ===\n")

    print(hello("Claude"))
    print()

    print(file_info("README.md"))
    print()

    print(count_lines("README.md"))
    print()

    print(list_files("."))
