#!/usr/bin/env python3
"""
完整使用示例 - 演示如何使用wechat-article-auto skill
"""
import sys
import os
from pathlib import Path

def main():
    """演示完整使用流程"""
    print("wechat-article-auto 完整使用示例")
    print("=" * 50)
    
    # 获取skill路径
    skill_root = Path(__file__).parent
    publish_script = skill_root / "tools" / "publish.py"
    
    print(f"Skill根目录: {skill_root}")
    print(f"发布脚本: {publish_script}")
    
    # 检查必要文件
    required_files = [
        skill_root / "config.json",
        publish_script,
        skill_root / "tools" / "wechat_api.py"
    ]
    
    print("\n检查必要文件:")
    for file_path in required_files:
        if file_path.exists():
            print(f"  [OK] {file_path.name}")
        else:
            print(f"  [ERROR] {file_path.name}不存在")
            return False
    
    # 检查配置
    print("\n检查配置:")
    try:
        import json
        with open(skill_root / "config.json", 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        if 'app_id' in config and 'app_secret' in config:
            print("  [OK] 配置完整")
        else:
            print("  [ERROR] 配置不完整")
            return False
    except Exception as e:
        print(f"  [ERROR] 配置检查失败: {e}")
        return False
    
    # 显示使用方法
    print("\n使用方法:")
    print("1. 完整发布:")
    print(f'   python "{publish_script}" 你的文章.md')
    print("\n2. 指定作者:")
    print(f'   python "{publish_script}" 你的文章.md --author "你的笔名"')
    print("\n3. 自定义摘要:")
    print(f'   python "{publish_script}" 你的文章.md --digest "文章摘要"')
    print("\n4. 只生成封面:")
    print(f'   python "{publish_script}" 你的文章.md --cover-only')
    print("\n5. 跳过去AI化:")
    print(f'   python "{publish_script}" 你的文章.md --no-deai')
    
    print("\n注意事项:")
    print("- 标题最多7个汉字（14字节GBK编码）")
    print("- 摘要最多60个汉字（120字节GBK编码）")
    print("- 封面图900×500像素")
    print("- 输出文件：文章_deai.md 和 文章_cover.png")
    
    print("\n故障排除:")
    print("1. 运行测试: python test_skill.py")
    print("2. 验证配置: python validate_config.py")
    print("3. 查看文档: README.md, EXAMPLES.md")
    
    return True

if __name__ == "__main__":
    if main():
        print("\n示例完成！现在可以开始使用skill了。")
        sys.exit(0)
    else:
        print("\n示例失败！请检查上述错误信息。")
        sys.exit(1)
