#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import shutil
from pathlib import Path

# 配置路径
GITBOOK_PATH = r"C:\Users\翟宇翔\Documents\Gitbook"
HUGO_CONTENT_PATH = r"C:\Users\翟宇翔\Documents\GameSDK\content\zh"

def extract_title_from_markdown(content):
    """从 Markdown 内容中提取标题"""
    # 查找第一个 H1 标题
    match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if match:
        return match.group(1).strip()
    return "无标题"

def convert_gitbook_hint(content):
    """转换 GitBook 的 hint 语法为 Hugo 支持的格式"""
    # 转换 {% hint style="success" %}...{% endhint %} 为 Hugo shortcode 或 HTML
    def hint_replacer(match):
        style = match.group(1)
        content = match.group(2).strip()
        
        # 根据样式选择合适的 Hugo shortcode 或 HTML
        if style == "success":
            return f'{{{{< hint type="success" >}}}}\n{content}\n{{{{< /hint >}}}}'
        elif style == "info":
            return f'{{{{< hint type="info" >}}}}\n{content}\n{{{{< /hint >}}}}'
        elif style == "warning":
            return f'{{{{< hint type="warning" >}}}}\n{content}\n{{{{< /hint >}}}}'
        elif style == "danger":
            return f'{{{{< hint type="danger" >}}}}\n{content}\n{{{{< /hint >}}}}'
        else:
            # 默认使用 info 样式
            return f'{{{{< hint type="info" >}}}}\n{content}\n{{{{< /hint >}}}}'
    
    # 匹配 GitBook hint 语法
    pattern = r'{%\s*hint\s+style="([^"]+)"\s*%}([\s\S]*?){%\s*endhint\s*%}'
    return re.sub(pattern, hint_replacer, content)

def add_front_matter(content, title, weight):
    """为 Markdown 文件添加 Hugo front matter"""
    # 提取原始内容（去掉可能的 front matter）
    lines = content.split('\n')
    original_content = content
    existing_description = None
    
    # 如果有 front matter，检查是否包含 description
    if lines[0].strip() == '---':
        in_front_matter = True
        content_start = 1
        for i, line in enumerate(lines[1:], 1):
            if line.strip() == '---':
                content_start = i + 1
                break
            elif line.startswith('description:'):
                existing_description = line.strip()
        original_content = '\n'.join(lines[content_start:]).strip()
    
    # 创建新的 front matter
    front_matter_lines = [
        '---',
        f'title: "{title}"',
        f'weight: {weight}'
    ]
    
    # 如果已有 description，则保留它
    if existing_description:
        front_matter_lines.append(existing_description)
    
    front_matter_lines.append('---')
    front_matter_lines.append('')
    
    # 组合 front matter 和原始内容
    front_matter = '\n'.join(front_matter_lines)
    
    return f'{front_matter}{original_content}'

def process_markdown_file(src_path, dest_path, weight):
    """处理单个 Markdown 文件"""
    # 读取源文件
    with open(src_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 提取标题
    title = extract_title_from_markdown(content)
    
    # 转换 GitBook 特有语法
    content = convert_gitbook_hint(content)
    
    # 添加 front matter
    content = add_front_matter(content, title, weight)
    
    # 写入目标文件
    with open(dest_path, 'w', encoding='utf-8') as f:
        f.write(content)

def parse_summary_md(summary_path):
    """解析 SUMMARY.md 文件，建立目录结构映射"""
    with open(summary_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 存储目录结构
    structure = []
    
    # 解析每一行
    lines = content.split('\n')
    for line in lines:
        # 匹配目录项
        match = re.match(r'^(\s*)\*\s*\[([^\]]+)\]\((.+)\)', line)
        if match:
            indent = len(match.group(1)) // 2  # 每两个空格为一级缩进
            title = match.group(2)
            path = match.group(3)
            structure.append({
                'indent': indent,
                'title': title,
                'path': path
            })
    
    return structure

def create_directory_structure(structure):
    """根据解析的目录结构创建目标目录"""
    # 创建根目录的 _index.md
    root_index_path = os.path.join(HUGO_CONTENT_PATH, '_index.md')
    readme_path = os.path.join(GITBOOK_PATH, 'README.md')
    
    if os.path.exists(readme_path):
        process_markdown_file(readme_path, root_index_path, 1)
    
    # 跟踪当前路径和权重
    path_stack = [HUGO_CONTENT_PATH]
    weight_counter = 2
    
    for item in structure:
        indent = item['indent']
        title = item['title']
        relative_path = item['path']
        
        # 调整路径栈以匹配当前缩进级别
        while len(path_stack) > indent + 1:
            path_stack.pop()
        
        # 确定当前目录
        current_dir = path_stack[-1]
        
        # 处理文件路径
        if relative_path.endswith('.md'):
            # 是一个 Markdown 文件
            src_file_path = os.path.join(GITBOOK_PATH, relative_path)
            
            # 如果是目录的 README.md，则使用 _index.md
            if os.path.basename(relative_path) == 'README.md':
                dir_name = os.path.dirname(relative_path)
                if dir_name:
                    # 创建目录
                    dest_dir = os.path.join(HUGO_CONTENT_PATH, dir_name)
                    os.makedirs(dest_dir, exist_ok=True)
                    dest_file_path = os.path.join(dest_dir, '_index.md')
                    path_stack.append(dest_dir)
                else:
                    dest_file_path = os.path.join(HUGO_CONTENT_PATH, '_index.md')
            else:
                # 普通 Markdown 文件
                dest_file_path = os.path.join(current_dir, os.path.basename(relative_path))
                # 如果需要，创建父目录
                dest_dir = os.path.dirname(dest_file_path)
                if dest_dir and not os.path.exists(dest_dir):
                    os.makedirs(dest_dir, exist_ok=True)
            
            # 处理文件
            if os.path.exists(src_file_path):
                process_markdown_file(src_file_path, dest_file_path, weight_counter)
                weight_counter += 1
        else:
            # 是一个目录项
            dest_dir = os.path.join(HUGO_CONTENT_PATH, relative_path)
            os.makedirs(dest_dir, exist_ok=True)
            path_stack.append(dest_dir)

def main():
    """主函数"""
    print("开始迁移 GitBook 到 Hugo...")
    
    # 清空目标目录
    if os.path.exists(HUGO_CONTENT_PATH):
        shutil.rmtree(HUGO_CONTENT_PATH)
    
    # 创建目标目录
    os.makedirs(HUGO_CONTENT_PATH, exist_ok=True)
    
    # 解析 SUMMARY.md
    summary_path = os.path.join(GITBOOK_PATH, 'SUMMARY.md')
    if not os.path.exists(summary_path):
        print(f"错误: 找不到 {summary_path}")
        return
    
    structure = parse_summary_md(summary_path)
    
    # 创建目录结构并迁移文件
    create_directory_structure(structure)
    
    print("迁移完成!")

if __name__ == "__main__":
    main()