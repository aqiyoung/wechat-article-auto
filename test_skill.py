#!/usr/bin/env python3
"""
自动化测试脚本 - 验证wechat-article-auto skill功能
每次修改后运行此脚本确保功能正常
"""
import sys
import os
import subprocess
import json
from pathlib import Path

# 获取skill根目录（当前脚本在skill根目录下）
SKILL_ROOT = Path(__file__).parent
TOOLS_DIR = SKILL_ROOT / "tools"

def test_publish_script():
    """测试publish.py基本功能"""
    print("=== 测试publish.py基本功能 ===")
    
    publish_script = TOOLS_DIR / "publish.py"
    
    if not publish_script.exists():
        print("[ERROR] publish.py不存在")
        return False
    
    # 测试帮助信息
    try:
        result = subprocess.run(
            [sys.executable, str(publish_script), "--help"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0:
            print("[OK] 帮助信息正常")
        else:
            print("[ERROR] 帮助信息异常")
            return False
    except Exception as e:
        print(f"[ERROR] 运行帮助信息失败: {e}")
        return False
    
    return True

def test_wechat_api():
    """测试wechat_api.py导入"""
    print("\n=== 测试wechat_api.py导入 ===")
    
    # 添加tools目录到路径
    sys.path.insert(0, str(TOOLS_DIR))
    
    try:
        from wechat_api import WeChatAPI, html_to_wechat_html
        print("[OK] wechat_api导入成功")
        
        # 测试html转换函数
        test_html = "# 测试\n\n这是一个**测试**段落。"
        result = html_to_wechat_html(test_html)
        if "<section><h1>测试</h1></section>" in result:
            print("[OK] HTML转换功能正常")
        else:
            print("[ERROR] HTML转换功能异常")
            return False
            
    except Exception as e:
        print(f"[ERROR] wechat_api导入失败: {e}")
        return False
    
    return True

def test_config():
    """测试配置文件"""
    print("\n=== 测试配置文件 ===")
    
    config_file = SKILL_ROOT / "config.json"
    
    if not config_file.exists():
        print("[ERROR] config.json不存在")
        return False
    
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        required_keys = ['app_id', 'app_secret']
        for key in required_keys:
            if key not in config:
                print(f"[ERROR] config.json缺少{key}")
                return False
        
        print("[OK] config.json格式正确")
        
    except Exception as e:
        print(f"[ERROR] config.json解析失败: {e}")
        return False
    
    return True

def test_dependencies():
    """测试依赖库"""
    print("\n=== 测试依赖库 ===")
    
    dependencies = ['requests', 'PIL']
    missing = []
    
    for dep in dependencies:
        try:
            if dep == 'PIL':
                import PIL
            else:
                __import__(dep)
            print(f"[OK] {dep}已安装")
        except ImportError:
            print(f"[ERROR] {dep}未安装")
            missing.append(dep)
    
    if missing:
        print(f"请安装缺失依赖: pip install {' '.join(missing)}")
        return False
    
    return True

def main():
    """运行所有测试"""
    print("wechat-article-auto 自动化测试")
    print("=" * 50)
    
    tests = [
        ("依赖库测试", test_dependencies),
        ("配置文件测试", test_config),
        ("wechat_api测试", test_wechat_api),
        ("publish.py测试", test_publish_script),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{test_name}...")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"[ERROR] {test_name}异常: {e}")
            results.append((test_name, False))
    
    # 汇总结果
    print("\n" + "=" * 50)
    print("测试结果汇总:")
    
    all_passed = True
    for test_name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"  {test_name}: {status}")
        if not result:
            all_passed = False
    
    if all_passed:
        print("\n所有测试通过！skill功能正常。")
        return 0
    else:
        print("\n有测试失败，请检查上述错误信息。")
        return 1

if __name__ == "__main__":
    sys.exit(main())
