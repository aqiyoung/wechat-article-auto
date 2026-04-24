#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号自动化发布工具
功能：文章润色 → 封面图生成 → 上传草稿箱
作者：aqiyoung
版本：1.0.0
"""

import os
import sys
import json
import re
import time
import requests
from pathlib import Path
from datetime import datetime
import hashlib
import hmac
import base64
from urllib.parse import urlencode
import random
import string

class WeChatAutoPublisher:
    """微信公众号自动化发布工具"""
    
    def __init__(self, config_path=None):
        """初始化配置"""
        if config_path is None:
            config_path = Path(__file__).parent.parent / "config" / "config.json"
        
        self.config = self.load_config(config_path)
        self.access_token = None
        self.token_expires_at = 0
        
    def load_config(self, config_path):
        """加载配置文件"""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"❌ 配置文件不存在: {config_path}")
            print("请复制 config.example.json 为 config.json 并填写配置")
            sys.exit(1)
    
    def get_access_token(self):
        """获取微信access_token"""
        # 检查token是否过期
        if self.access_token and time.time() < self.token_expires_at:
            return self.access_token
        
        app_id = self.config['wechat']['app_id']
        app_secret = self.config['wechat']['app_secret']
        
        url = f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={app_id}&secret={app_secret}"
        
        try:
            resp = requests.get(url, timeout=10)
            data = resp.json()
            
            if 'access_token' in data:
                self.access_token = data['access_token']
                self.token_expires_at = time.time() + data.get('expires_in', 7200) - 300  # 提前5分钟过期
                print(f"✅ 获取access_token成功")
                return self.access_token
            else:
                print(f"❌ 获取access_token失败: {data}")
                return None
        except Exception as e:
            print(f"❌ 获取access_token异常: {e}")
            return None
    
    def polish_article(self, content, style="tech"):
        """
        AI去味润色文章
        style: tech(技术干货), story(故事叙事), opinion(观点评论)
        """
        print("🎨 开始AI去味润色...")
        
        # 润色策略
        polish_strategies = {
            "tech": {
                "openings": ["说实话，", "其实，", "讲真，", "说白了，"],
                "transitions": ["不过话说回来，", "这里有个坑，", "你可能想不到，", "关键是，"],
                "closings": ["总结一下，", "最后说一句，", "划重点：", "记住这几点："],
                "emotions": ["（别问我怎么知道的）", "（踩过坑的都懂）", "（血泪教训）", "（亲测有效）"]
            },
            "story": {
                "openings": ["那天，", "记得有一次，", "说起来，", "你猜怎么着，"],
                "transitions": ["结果，", "没想到，", "更绝的是，", "然后呢，"],
                "closings": ["后来我才明白，", "现在想想，", "所以啊，", "这就是生活。"],
                "emotions": ["（笑）", "（哭）", "（震惊）", "（恍然大悟）"]
            },
            "opinion": {
                "openings": ["我觉得，", "说真的，", "我的观点是，", "说实话，"],
                "transitions": ["但是，", "不过，", "问题是，", "关键是，"],
                "closings": ["所以，", "因此，", "我的建议是，", "总之，"],
                "emotions": ["（个人观点）", "（不喜勿喷）", "（欢迎讨论）", "（仅供参考）"]
            }
        }
        
        strategy = polish_strategies.get(style, polish_strategies["tech"])
        
        # 处理内容
        lines = content.split('\n')
        polished_lines = []
        
        for i, line in enumerate(lines):
            if not line.strip():
                polished_lines.append(line)
                continue
            
            # 处理标题（保持原样）
            if line.startswith('#'):
                polished_lines.append(line)
                continue
            
            # 处理段落
            polished_line = line
            
            # 1. 去除模板化连接词
            template_words = ['首先', '其次', '最后', '综上所述', '总而言之', '总之']
            for word in template_words:
                if word in polished_line:
                    # 替换为更自然的表达
                    replacements = {
                        '首先': random.choice(strategy["openings"]),
                        '其次': random.choice(strategy["transitions"]),
                        '最后': random.choice(strategy["closings"]),
                        '综上所述': random.choice(strategy["closings"]),
                        '总而言之': random.choice(strategy["closings"]),
                        '总之': random.choice(strategy["closings"])
                    }
                    polished_line = polished_line.replace(word, replacements.get(word, word))
            
            # 2. 添加情感词（随机添加，概率30%）
            if random.random() < 0.3 and not polished_line.startswith('```'):
                emotion = random.choice(strategy["emotions"])
                if not any(e in polished_line for e in strategy["emotions"]):
                    polished_line += f" {emotion}"
            
            # 3. 添加口语化表达（随机添加，概率20%）
            if random.random() < 0.2 and len(polished_line) > 20 and not polished_line.startswith('```'):
                oral_expressions = ['其实', '说实话', '讲真', '说白了', '你知道吗']
                if not any(expr in polished_line for expr in oral_expressions):
                    polished_line = random.choice(oral_expressions) + '，' + polished_line
            
            polished_lines.append(polished_line)
        
        result = '\n'.join(polished_lines)
        
        # 4. 检查并修复AI痕迹
        ai痕迹 = ['首先', '其次', '最后', '综上所述', '总而言之', '总之', '第一', '第二', '第三']
        for 痕迹 in ai痕迹:
            if 痕迹 in result:
                print(f"⚠️  发现AI痕迹: {痕迹}")
        
        print("✅ AI去味润色完成")
        return result
    
    def generate_cover_image(self, title, output_path=None):
        """生成封面图"""
        print("🖼️  开始生成封面图...")
        
        if output_path is None:
            output_path = Path(__file__).parent.parent / "output" / "cover.png"
            output_path.parent.mkdir(exist_ok=True)
        
        # 封面图配置
        cover_config = self.config.get('cover', {})
        width = cover_config.get('width', 900)
        height = cover_config.get('height', 500)
        bg_color = cover_config.get('background_color', '#1a1a2e')
        text_color = cover_config.get('text_color', '#ffffff')
        font_size = cover_config.get('font_size', 48)
        
        try:
            from PIL import Image, ImageDraw, ImageFont
            import textwrap
            
            # 创建图片
            img = Image.new('RGB', (width, height), bg_color)
            draw = ImageDraw.Draw(img)
            
            # 尝试加载字体
            font_paths = [
                "C:/Windows/Fonts/msyh.ttc",  # 微软雅黑
                "C:/Windows/Fonts/simhei.ttf",  # 黑体
                "C:/Windows/Fonts/simsun.ttc",  # 宋体
                "/System/Library/Fonts/PingFang.ttc",  # macOS
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"  # Linux
            ]
            
            font = None
            for font_path in font_paths:
                if os.path.exists(font_path):
                    try:
                        font = ImageFont.truetype(font_path, font_size)
                        break
                    except:
                        continue
            
            if font is None:
                font = ImageFont.load_default()
            
            # 处理标题换行
            max_chars_per_line = width // (font_size * 2)  # 估算每行字符数
            wrapped_title = textwrap.fill(title, width=max_chars_per_line)
            
            # 计算文本位置（居中）
            bbox = draw.textbbox((0, 0), wrapped_title, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            x = (width - text_width) // 2
            y = (height - text_height) // 2
            
            # 绘制文本
            draw.text((x, y), wrapped_title, fill=text_color, font=font)
            
            # 添加装饰元素
            # 顶部装饰线
            draw.rectangle([(50, 30), (width-50, 35)], fill='#e94560')
            # 底部装饰线
            draw.rectangle([(50, height-35), (width-50, height-30)], fill='#e94560')
            
            # 保存图片
            img.save(output_path, 'PNG', quality=95)
            print(f"✅ 封面图已生成: {output_path}")
            return str(output_path)
            
        except ImportError:
            print("❌ 未安装PIL库，无法生成封面图")
            print("请运行: pip install Pillow")
            return None
        except Exception as e:
            print(f"❌ 生成封面图失败: {e}")
            return None
    
    def upload_image_to_wechat(self, image_path):
        """上传图片到微信素材库"""
        print(f"📤 上传图片到微信: {image_path}")
        
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={access_token}&type=image"
        
        try:
            with open(image_path, 'rb') as f:
                files = {'media': f}
                resp = requests.post(url, files=files, timeout=30)
            
            data = resp.json()
            
            if 'media_id' in data:
                print(f"✅ 图片上传成功，media_id: {data['media_id']}")
                return data['media_id']
            else:
                print(f"❌ 图片上传失败: {data}")
                return None
        except Exception as e:
            print(f"❌ 图片上传异常: {e}")
            return None
    
    def create_draft(self, title, content, author=None, digest=None, cover_media_id=None):
        """创建微信公众号草稿"""
        print(f"📝 创建草稿: {title}")
        
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        if author is None:
            author = self.config['wechat'].get('default_author', 'AI助手')
        
        if digest is None:
            # 从内容中提取摘要（前100个字符）
            clean_content = re.sub(r'[#*`\[\]()!]', '', content)
            digest = clean_content[:100] + '...' if len(clean_content) > 100 else clean_content
        
        # 构建草稿数据
        articles = [{
            "title": title,
            "author": author,
            "digest": digest,
            "content": content,
            "content_source_url": self.config['wechat'].get('content_source_url', ''),
            "need_open_comment": self.config['wechat'].get('need_open_comment', 0),
            "only_fans_can_comment": self.config['wechat'].get('only_fans_can_comment', 0)
        }]
        
        # 如果有封面图，添加到草稿
        if cover_media_id:
            articles[0]["thumb_media_id"] = cover_media_id
        
        data = {
            "articles": articles
        }
        
        url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}"
        
        try:
            resp = requests.post(url, json=data, timeout=30)
            result = resp.json()
            
            if 'media_id' in result:
                print(f"✅ 草稿创建成功，media_id: {result['media_id']}")
                return result['media_id']
            else:
                print(f"❌ 草稿创建失败: {result}")
                return None
        except Exception as e:
            print(f"❌ 草稿创建异常: {e}")
            return None
    
    def process_article(self, title, content, style="tech", generate_cover=True):
        """处理文章的完整流程"""
        print(f"🚀 开始处理文章: {title}")
        print("=" * 50)
        
        # 1. AI去味润色
        polished_content = self.polish_article(content, style)
        
        # 2. 生成封面图
        cover_path = None
        cover_media_id = None
        if generate_cover:
            cover_path = self.generate_cover_image(title)
            if cover_path:
                # 3. 上传封面图到微信
                cover_media_id = self.upload_image_to_wechat(cover_path)
        
        # 4. 创建草稿
        draft_media_id = self.create_draft(
            title=title,
            content=polished_content,
            cover_media_id=cover_media_id
        )
        
        print("=" * 50)
        if draft_media_id:
            print(f"🎉 文章处理完成！")
            print(f"📝 草稿ID: {draft_media_id}")
            print(f"🔗 管理地址: https://mp.weixin.qq.com/")
            return {
                "success": True,
                "draft_media_id": draft_media_id,
                "cover_path": cover_path,
                "polished_content": polished_content
            }
        else:
            print(f"❌ 文章处理失败")
            return {
                "success": False,
                "error": "草稿创建失败"
            }

def main():
    """主函数"""
    if len(sys.argv) < 3:
        print("用法: python auto_polish_and_publish.py <标题> <内容文件> [风格]")
        print("风格: tech(默认), story, opinion")
        sys.exit(1)
    
    title = sys.argv[1]
    content_file = sys.argv[2]
    style = sys.argv[3] if len(sys.argv) > 3 else "tech"
    
    # 读取内容文件
    try:
        with open(content_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"❌ 内容文件不存在: {content_file}")
        sys.exit(1)
    
    # 创建发布工具实例
    publisher = WeChatAutoPublisher()
    
    # 处理文章
    result = publisher.process_article(title, content, style)
    
    # 输出结果
    print("\n" + "=" * 50)
    print("📊 处理结果:")
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()