#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
封面图生成器 - 美化版
支持多种风格：科技感、简约、渐变、暗黑
作者：aqiyoung
"""

import os
import sys
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

class CoverGenerator:
    """封面图生成器"""
    
    # 预设配色方案
    COLOR_SCHEMES = {
        "tech": {
            "name": "科技感",
            "bg_gradient": [(26, 26, 46), (22, 33, 62)],
            "accent": (233, 69, 96),
            "text": (255, 255, 255),
            "secondary": (102, 126, 234),
            "emoji": "🚀"
        },
        "ocean": {
            "name": "海洋风",
            "bg_gradient": [(0, 100, 148), (0, 50, 80)],
            "accent": (0, 200, 180),
            "text": (255, 255, 255),
            "secondary": (100, 200, 255),
            "emoji": "🌊"
        },
        "sunset": {
            "name": "日落",
            "bg_gradient": [(255, 94, 77), (255, 154, 0)],
            "accent": (255, 255, 255),
            "text": (255, 255, 255),
            "secondary": (255, 200, 100),
            "emoji": "🌅"
        },
        "forest": {
            "name": "森林",
            "bg_gradient": [(34, 139, 34), (0, 100, 0)],
            "accent": (144, 238, 144),
            "text": (255, 255, 255),
            "secondary": (50, 205, 50),
            "emoji": "🌲"
        },
        "dark": {
            "name": "暗黑",
            "bg_gradient": [(20, 20, 30), (40, 40, 50)],
            "accent": (255, 100, 100),
            "text": (255, 255, 255),
            "secondary": (100, 100, 120),
            "emoji": "🌙"
        },
        "purple": {
            "name": "紫韵",
            "bg_gradient": [(75, 0, 130), (138, 43, 226)],
            "accent": (255, 215, 0),
            "text": (255, 255, 255),
            "secondary": (186, 85, 211),
            "emoji": "💜"
        }
    }
    
    def __init__(self, width=900, height=500):
        self.width = width
        self.height = height
        self.font_paths = [
            "C:/Windows/Fonts/msyh.ttc",  # 微软雅黑
            "C:/Windows/Fonts/msyhbd.ttc",  # 微软雅黑粗体
            "C:/Windows/Fonts/simhei.ttf",  # 黑体
            "C:/Windows/Fonts/simsun.ttc",  # 宋体
            "/System/Library/Fonts/PingFang.ttc",  # macOS
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"  # Linux
        ]
    
    def _load_font(self, size, bold=False):
        """加载字体"""
        for font_path in self.font_paths:
            if os.path.exists(font_path):
                try:
                    return ImageFont.truetype(font_path, size)
                except:
                    continue
        return ImageFont.load_default()
    
    def _create_gradient_bg(self, color1, color2):
        """创建渐变背景"""
        img = Image.new('RGB', (self.width, self.height))
        draw = ImageDraw.Draw(img)
        
        for y in range(self.height):
            ratio = y / self.height
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            draw.line([(0, y), (self.width, y)], fill=(r, g, b))
        
        return img
    
    def _add_geometric_shapes(self, draw, accent_color, count=5):
        """添加几何装饰"""
        for _ in range(count):
            shape_type = random.choice(['circle', 'triangle', 'line'])
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            size = random.randint(20, 80)
            alpha = random.randint(30, 80)
            
            color = (*accent_color, alpha)
            
            if shape_type == 'circle':
                draw.ellipse([x-size, y-size, x+size, y+size], outline=color, width=2)
            elif shape_type == 'triangle':
                points = [
                    (x, y - size),
                    (x - size, y + size),
                    (x + size, y + size)
                ]
                draw.polygon(points, outline=color, width=2)
            elif shape_type == 'line':
                angle = random.uniform(0, math.pi)
                x2 = x + int(size * math.cos(angle))
                y2 = y + int(size * math.sin(angle))
                draw.line([(x, y), (x2, y2)], fill=color, width=2)
    
    def _add_particles(self, draw, color, count=30):
        """添加粒子效果"""
        for _ in range(count):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            size = random.randint(1, 3)
            alpha = random.randint(50, 150)
            draw.ellipse([x-size, y-size, x+size, y+size], fill=(*color, alpha))
    
    def _wrap_text(self, text, max_width, font):
        """文本换行"""
        lines = []
        current_line = ""
        
        for char in text:
            test_line = current_line + char
            bbox = font.getbbox(test_line)
            if bbox[2] - bbox[0] <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = char
        
        if current_line:
            lines.append(current_line)
        
        return lines
    
    def generate(self, title, output_path, style="tech", subtitle=None, author=None):
        """生成封面图"""
        print(f"🎨 生成封面图 (风格: {self.COLOR_SCHEMES[style]['name']})...")
        
        # 获取配色方案
        scheme = self.COLOR_SCHEMES[style]
        
        # 创建渐变背景
        img = self._create_gradient_bg(scheme["bg_gradient"][0], scheme["bg_gradient"][1])
        
        # 转换为RGBA以支持透明度
        img = img.convert('RGBA')
        overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        # 添加装饰元素
        self._add_geometric_shapes(draw, scheme["accent"], count=8)
        self._add_particles(draw, scheme["secondary"], count=50)
        
        # 合成图层
        img = Image.alpha_composite(img, overlay)
        draw = ImageDraw.Draw(img)
        
        # 添加顶部装饰线
        draw.rectangle([(40, 25), (self.width-40, 30)], fill=scheme["accent"])
        
        # 添加底部装饰线
        draw.rectangle([(40, self.height-30), (self.width-40, self.height-25)], fill=scheme["accent"])
        
        # 添加角落装饰
        corner_size = 40
        # 左上角
        draw.polygon([(40, 40), (40+corner_size, 40), (40, 40+corner_size)], fill=scheme["accent"])
        # 右上角
        draw.polygon([(self.width-40, 40), (self.width-40-corner_size, 40), (self.width-40, 40+corner_size)], fill=scheme["accent"])
        # 左下角
        draw.polygon([(40, self.height-40), (40+corner_size, self.height-40), (40, self.height-40-corner_size)], fill=scheme["accent"])
        # 右下角
        draw.polygon([(self.width-40, self.height-40), (self.width-40-corner_size, self.height-40), (self.width-40, self.height-40-corner_size)], fill=scheme["accent"])
        
        # 加载字体
        title_font = self._load_font(52, bold=True)
        subtitle_font = self._load_font(28)
        author_font = self._load_font(22)
        
        # 处理标题
        max_text_width = self.width - 160
        title_lines = self._wrap_text(title, max_text_width, title_font)
        
        # 计算标题位置（垂直居中偏上）
        line_height = 65
        total_title_height = len(title_lines) * line_height
        start_y = (self.height - total_title_height) // 2 - 30
        
        # 绘制标题（带阴影效果）
        for i, line in enumerate(title_lines):
            bbox = title_font.getbbox(line)
            text_width = bbox[2] - bbox[0]
            x = (self.width - text_width) // 2
            y = start_y + i * line_height
            
            # 阴影
            draw.text((x+3, y+3), line, fill=(0, 0, 0, 100), font=title_font)
            # 主文本
            draw.text((x, y), line, fill=scheme["text"], font=title_font)
        
        # 绘制副标题
        if subtitle:
            bbox = subtitle_font.getbbox(subtitle)
            text_width = bbox[2] - bbox[0]
            x = (self.width - text_width) // 2
            y = start_y + total_title_height + 20
            draw.text((x, y), subtitle, fill=scheme["secondary"], font=subtitle_font)
        
        # 绘制作者
        if author:
            author_text = f"✍️ {author}"
            bbox = author_font.getbbox(author_text)
            text_width = bbox[2] - bbox[0]
            x = (self.width - text_width) // 2
            y = self.height - 70
            draw.text((x, y), author_text, fill=scheme["text"], font=author_font)
        
        # 添加emoji装饰
        emoji_font = self._load_font(36)
        draw.text((60, 60), scheme["emoji"], fill=scheme["text"], font=emoji_font)
        draw.text((self.width-100, self.height-80), scheme["emoji"], fill=scheme["text"], font=emoji_font)
        
        # 保存图片
        img = img.convert('RGB')
        img.save(output_path, 'PNG', quality=95)
        print(f"✅ 封面图已生成: {output_path}")
        
        return output_path

def main():
    """命令行入口"""
    if len(sys.argv) < 3:
        print("用法: python cover_generator.py <标题> <输出路径> [风格] [副标题] [作者]")
        print("风格: tech(默认), ocean, sunset, forest, dark, purple")
        sys.exit(1)
    
    title = sys.argv[1]
    output_path = sys.argv[2]
    style = sys.argv[3] if len(sys.argv) > 3 else "tech"
    subtitle = sys.argv[4] if len(sys.argv) > 4 else None
    author = sys.argv[5] if len(sys.argv) > 5 else None
    
    generator = CoverGenerator()
    generator.generate(title, output_path, style, subtitle, author)

if __name__ == "__main__":
    main()