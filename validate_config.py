#!/usr/bin/env python3
"""
配置验证工具 - 检查config.json是否正确配置
"""
import json
import sys
from pathlib import Path

def validate_config():
    """验证配置文件"""
    print("wechat-article-auto 配置验证")
    print("=" * 40)
    
    # 获取配置文件路径
    config_path = Path(__file__).parent.parent / "config.json"
    
    if not config_path.exists():
        print("[ERROR] config.json不存在")
        print("请创建config.json文件，格式如下：")
        print("""
{
  "app_id": "你的微信公众号AppID",
  "app_secret": "你的微信公众号AppSecret",
  "default_author": "默认作者名（可选）",
  "default_thumb_media_id": "默认封面图media_id（可选）",
  "content_format": "html"
}
        """)
        return False
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print("[OK] config.json格式正确")
        
        # 检查必要字段
        required_fields = ['app_id', 'app_secret']
        missing_fields = []
        
        for field in required_fields:
            if field not in config:
                missing_fields.append(field)
            elif not config[field]:
                missing_fields.append(f"{field}(空值)")
        
        if missing_fields:
            print(f"[ERROR] 缺少必要字段: {', '.join(missing_fields)}")
            return False
        
        print("[OK] 必要字段完整")
        
        # 检查AppID格式
        app_id = config['app_id']
        if not app_id.startswith('wx') or len(app_id) != 18:
            print(f"[WARN] AppID格式可能不正确: {app_id}")
        else:
            print("[OK] AppID格式正确")
        
        # 检查AppSecret格式
        app_secret = config['app_secret']
        if len(app_secret) != 32:
            print(f"[WARN] AppSecret长度可能不正确: {len(app_secret)}字符")
        else:
            print("[OK] AppSecret长度正确")
        
        # 显示配置摘要
        print("\n配置摘要:")
        print(f"  AppID: {app_id[:8]}...{app_id[-4:]}")
        print(f"  AppSecret: {app_secret[:8]}...{app_secret[-4:]}")
        
        if config.get('default_author'):
            print(f"  默认作者: {config['default_author']}")
        else:
            print("  默认作者: 未设置")
        
        if config.get('default_thumb_media_id'):
            print(f"  默认封面: {config['default_thumb_media_id'][:20]}...")
        else:
            print("  默认封面: 未设置")
        
        return True
        
    except json.JSONDecodeError as e:
        print(f"[ERROR] config.json格式错误: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] 读取config.json失败: {e}")
        return False

def main():
    """主函数"""
    if validate_config():
        print("\n配置验证通过！")
        return 0
    else:
        print("\n配置验证失败！")
        return 1

if __name__ == "__main__":
    sys.exit(main())
