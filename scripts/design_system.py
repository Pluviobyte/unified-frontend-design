#!/usr/bin/env python3
"""
Design System Search Tool
Unified Frontend Design Skill

搜索设计系统数据库（配色、字体、风格、UX规则）

Usage:
    python3 design_system.py "<keywords>" --design-system
    python3 design_system.py "<keywords>" --domain color
    python3 design_system.py "<keywords>" --domain typography
    python3 design_system.py "<keywords>" --domain style
    python3 design_system.py "<keywords>" --domain ux
"""

import csv
import sys
import os
from pathlib import Path

# 获取脚本所在目录
SCRIPT_DIR = Path(__file__).parent.parent
DATA_DIR = SCRIPT_DIR / "data"

def load_csv(filename):
    """加载CSV文件"""
    filepath = DATA_DIR / filename
    if not filepath.exists():
        return []

    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)

def search_data(data, keywords, fields=None):
    """在数据中搜索关键词"""
    keywords_lower = keywords.lower().split()
    results = []

    for row in data:
        score = 0
        searchable = ' '.join(str(v).lower() for v in row.values())

        for kw in keywords_lower:
            if kw in searchable:
                score += 1

        if score > 0:
            results.append((score, row))

    # 按分数排序
    results.sort(key=lambda x: x[0], reverse=True)
    return [r[1] for r in results]

def search_colors(keywords, limit=5):
    """搜索配色方案"""
    data = load_csv("colors.csv")
    results = search_data(data, keywords)[:limit]

    print(f"\n## 配色方案推荐 (找到 {len(results)} 个)")
    print("-" * 50)

    for i, r in enumerate(results, 1):
        print(f"\n### {i}. {r.get('Product Type', 'Unknown')}")
        print(f"- Primary: {r.get('Primary (Hex)', 'N/A')}")
        print(f"- Secondary: {r.get('Secondary (Hex)', 'N/A')}")
        print(f"- CTA: {r.get('CTA (Hex)', 'N/A')}")
        print(f"- Background: {r.get('Background (Hex)', 'N/A')}")
        print(f"- Text: {r.get('Text (Hex)', 'N/A')}")
        if r.get('Notes'):
            print(f"- Notes: {r.get('Notes')}")

def search_typography(keywords, limit=5):
    """搜索字体配对"""
    data = load_csv("typography.csv")
    results = search_data(data, keywords)[:limit]

    print(f"\n## 字体配对推荐 (找到 {len(results)} 个)")
    print("-" * 50)

    for i, r in enumerate(results, 1):
        print(f"\n### {i}. {r.get('Font Pairing Name', 'Unknown')}")
        print(f"- Heading: {r.get('Heading Font', 'N/A')}")
        print(f"- Body: {r.get('Body Font', 'N/A')}")
        print(f"- Mood: {r.get('Mood/Style Keywords', 'N/A')}")
        print(f"- Best For: {r.get('Best For', 'N/A')}")
        if r.get('Google Fonts URL'):
            print(f"- Google Fonts: {r.get('Google Fonts URL')}")

def search_styles(keywords, limit=5):
    """搜索风格"""
    data = load_csv("styles.csv")
    results = search_data(data, keywords)[:limit]

    print(f"\n## 风格推荐 (找到 {len(results)} 个)")
    print("-" * 50)

    for i, r in enumerate(results, 1):
        print(f"\n### {i}. {r.get('Style Category', 'Unknown')}")
        print(f"- Keywords: {r.get('Keywords', 'N/A')}")
        print(f"- Colors: {r.get('Primary Colors', 'N/A')}")
        print(f"- Effects: {r.get('Effects & Animation', 'N/A')}")
        print(f"- Best For: {r.get('Best For', 'N/A')}")

def search_ux(keywords, limit=10):
    """搜索UX规则"""
    data = load_csv("ux-rules.csv")
    results = search_data(data, keywords)[:limit]

    print(f"\n## UX最佳实践 (找到 {len(results)} 条)")
    print("-" * 50)

    for i, r in enumerate(results, 1):
        print(f"\n{i}. **{r.get('Rule', 'Unknown')}**")
        print(f"   {r.get('Description', 'N/A')}")

def generate_design_system(keywords):
    """生成完整设计系统"""
    print("=" * 60)
    print(f"  设计系统生成: {keywords}")
    print("=" * 60)

    search_colors(keywords, 3)
    search_typography(keywords, 3)
    search_styles(keywords, 3)
    search_ux(keywords, 5)

    print("\n" + "=" * 60)
    print("  设计系统生成完成")
    print("=" * 60)

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    keywords = sys.argv[1]

    if "--design-system" in sys.argv:
        generate_design_system(keywords)
    elif "--domain" in sys.argv:
        domain_idx = sys.argv.index("--domain") + 1
        if domain_idx < len(sys.argv):
            domain = sys.argv[domain_idx]
            if domain == "color":
                search_colors(keywords)
            elif domain == "typography":
                search_typography(keywords)
            elif domain == "style":
                search_styles(keywords)
            elif domain == "ux":
                search_ux(keywords)
            else:
                print(f"Unknown domain: {domain}")
    else:
        generate_design_system(keywords)

if __name__ == "__main__":
    main()
