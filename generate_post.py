import ollama
import time
import yaml
import re

def parse_frontmatter(content):
    """手动解析 --- 分隔的 YAML front matter"""
    if content.startswith('---'):
        # 找到第二个 ---
        parts = re.split(r'^---\s*$', content, maxsplit=2, flags=re.MULTILINE)
        if len(parts) >= 3:
            yaml_part = parts[1].strip()
            body = parts[2].strip()
            try:
                metadata = yaml.safe_load(yaml_part) or {}
            except:
                metadata = {}
            return metadata, body
    return {}, content

# 示例：从文件或字符串读取 raw
# 假设 raw 是你已有的变量
raw = """---
title: My Post
date: 2026-05-28
---
This is the content.
"""

metadata, body = parse_frontmatter(raw)
print("Metadata:", metadata)
print("Body:", body)
