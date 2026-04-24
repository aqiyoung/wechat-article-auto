#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号HTML转换器
将Markdown转换为微信公众号兼容的HTML格式
支持代码高亮、表格、引用块等
"""

import re
import html as html_module

class WeChatHTMLConverter:
    """微信公众号HTML转换器"""
    
    # 代码块样式（微信公众号兼容）
    CODE_BLOCK_STYLE = '''
    <section style="background-color: #2d3748; border-radius: 8px; padding: 16px; margin: 16px 0; overflow-x: auto;">
        <pre style="color: #e2e8f0; font-family: 'Courier New', monospace; font-size: 13px; line-height: 1.6; margin: 0; white-space: pre-wrap;">{code}</pre>
    </section>
    '''
    
    # 行内代码样式
    INLINE_CODE_STYLE = '''
    <code style="background-color: #f1f5f9; color: #e74c3c; padding: 2px 6px; border-radius: 4px; font-family: 'Courier New', monospace; font-size: 13px;">{code}</code>
    '''
    
    # 引用块样式
    BLOCKQUOTE_STYLE = '''
    <section style="background-color: #f8f9fa; border-left: 4px solid #667eea; padding: 16px; margin: 16px 0; border-radius: 0 8px 8px 0;">
        <p style="color: #555; font-style: italic; margin: 0;">{content}</p>
    </section>
    '''
    
    # 标题样式
    H1_STYLE = '''
    <h2 style="color: #2c3e50; font-size: 20px; margin: 24px 0 16px; padding-bottom: 8px; border-bottom: 3px solid #667eea;">
        📌 {text}
    </h2>
    '''
    
    H2_STYLE = '''
    <h3 style="color: #34495e; font-size: 18px; margin: 20px 0 12px;">
        🔹 {text}
    </h3>
    '''
    
    H3_STYLE = '''
    <h4 style="color: #5d6d7e; font-size: 16px; margin: 16px 0 10px;">
        🔸 {text}
    </h4>
    '''
    
    # 表格样式
    TABLE_STYLE = '''
    <table style="width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 14px;">
        <thead>
            <tr style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
                {headers}
            </tr>
        </thead>
        <tbody>
            {rows}
        </tbody>
    </table>
    '''
    
    # 列表样式
    UL_STYLE = '''
    <ul style="margin: 12px 0; padding-left: 20px;">
        {items}
    </ul>
    '''
    
    OL_STYLE = '''
    <ol style="margin: 12px 0; padding-left: 20px;">
        {items}
    </ol>
    '''
    
    LI_STYLE = '''
    <li style="margin: 6px 0; line-height: 1.6;">✅ {text}</li>
    '''
    
    # 分割线样式
    HR_STYLE = '''
    <hr style="border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent); margin: 24px 0;">
    '''
    
    def __init__(self):
        self.in_code_block = False
        self.code_buffer = []
        self.code_lang = ""
    
    def convert(self, markdown_content):
        """转换Markdown为微信HTML"""
        lines = markdown_content.split('\n')
        html_parts = []
        i = 0
        
        while i < len(lines):
            line = lines[i]
            
            # 处理代码块
            if line.strip().startswith('```'):
                if not self.in_code_block:
                    # 开始代码块
                    self.in_code_block = True
                    self.code_buffer = []
                    self.code_lang = line.strip()[3:].strip()
                    i += 1
                    continue
                else:
                    # 结束代码块
                    self.in_code_block = False
                    code_html = self._format_code_block('\n'.join(self.code_buffer))
                    html_parts.append(code_html)
                    i += 1
                    continue
            
            if self.in_code_block:
                self.code_buffer.append(line)
                i += 1
                continue
            
            # 处理标题
            if line.startswith('#'):
                html_parts.append(self._convert_heading(line))
                i += 1
                continue
            
            # 处理表格
            if '|' in line and i + 1 < len(lines) and '---' in lines[i + 1]:
                table_html, skip = self._convert_table(lines, i)
                html_parts.append(table_html)
                i += skip
                continue
            
            # 处理引用块
            if line.startswith('>'):
                quote_lines = []
                while i < len(lines) and lines[i].startswith('>'):
                    quote_lines.append(lines[i][1:].strip())
                    i += 1
                html_parts.append(self._format_blockquote('\n'.join(quote_lines)))
                continue
            
            # 处理无序列表
            if line.strip().startswith('- '):
                list_items = []
                while i < len(lines) and lines[i].strip().startswith('- '):
                    list_items.append(lines[i].strip()[2:])
                    i += 1
                html_parts.append(self._format_ul(list_items))
                continue
            
            # 处理有序列表
            if re.match(r'^\d+\.\s', line.strip()):
                list_items = []
                while i < len(lines) and re.match(r'^\d+\.\s', lines[i].strip()):
                    list_items.append(re.sub(r'^\d+\.\s', '', lines[i].strip()))
                    i += 1
                html_parts.append(self._format_ol(list_items))
                continue
            
            # 处理分割线
            if line.strip() in ['---', '***', '___']:
                html_parts.append(self.HR_STYLE)
                i += 1
                continue
            
            # 处理段落
            if line.strip():
                # 处理行内格式
                processed = self._convert_inline_format(line)
                html_parts.append(f'<p style="margin: 12px 0; line-height: 1.8; color: #444;">{processed}</p>')
            
            i += 1
        
        return '\n'.join(html_parts)
    
    def _convert_heading(self, line):
        """转换标题"""
        level = len(line) - len(line.lstrip('#'))
        text = line.lstrip('#').strip()
        
        if level == 1:
            return self.H1_STYLE.format(text=text)
        elif level == 2:
            return self.H2_STYLE.format(text=text)
        else:
            return self.H3_STYLE.format(text=text)
    
    def _convert_table(self, lines, start_idx):
        """转换表格"""
        # 解析表头
        header_line = lines[start_idx]
        headers = [h.strip() for h in header_line.split('|') if h.strip()]
        
        # 跳过分隔行
        i = start_idx + 2
        
        # 解析数据行
        rows = []
        while i < len(lines) and '|' in lines[i] and not lines[i].strip().startswith('#'):
            cells = [c.strip() for c in lines[i].split('|') if c.strip()]
            if cells:
                rows.append(cells)
            i += 1
        
        # 生成HTML
        header_html = ''.join([f'<th style="padding: 12px; color: white; font-weight: 600;">{h}</th>' for h in headers])
        
        rows_html = []
        for row in rows:
            cells_html = ''.join([f'<td style="padding: 10px; border-bottom: 1px solid #eee;">{c}</td>' for c in row])
            rows_html.append(f'<tr>{cells_html}</tr>')
        
        table_html = self.TABLE_STYLE.format(
            headers=header_html,
            rows='\n'.join(rows_html)
        )
        
        return table_html, i - start_idx
    
    def _convert_inline_format(self, text):
        """转换行内格式"""
        # 转义HTML
        text = html_module.escape(text)
        
        # 粗体
        text = re.sub(r'\*\*(.+?)\*\*', r'<strong style="color: #e74c3c; font-weight: 700;">\1</strong>', text)
        
        # 斜体
        text = re.sub(r'\*(.+?)\*', r'<em style="color: #9b59b6; font-style: italic;">\1</em>', text)
        
        # 行内代码
        text = re.sub(r'`([^`]+)`', self._inline_code_repl, text)
        
        # 链接
        text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" style="color: #667eea; text-decoration: none;">\1</a>', text)
        
        # 图片
        text = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1" style="max-width: 100%; border-radius: 8px;">', text)
        
        return text
    
    def _inline_code_repl(self, match):
        """行内代码替换"""
        code = match.group(1)
        return self.INLINE_CODE_STYLE.format(code=code)
    
    def _format_code_block(self, code):
        """格式化代码块"""
        # 转义HTML
        code = html_module.escape(code)
        return self.CODE_BLOCK_STYLE.format(code=code)
    
    def _format_blockquote(self, content):
        """格式化引用块"""
        content = self._convert_inline_format(content)
        return self.BLOCKQUOTE_STYLE.format(content=content)
    
    def _format_ul(self, items):
        """格式化无序列表"""
        items_html = []
        for item in items:
            processed = self._convert_inline_format(item)
            items_html.append(self.LI_STYLE.format(text=processed))
        return self.UL_STYLE.format(items='\n'.join(items_html))
    
    def _format_ol(self, items):
        """格式化有序列表"""
        items_html = []
        for i, item in enumerate(items, 1):
            processed = self._convert_inline_format(item)
            items_html.append(f'<li style="margin: 6px 0; line-height: 1.6;">{i}. {processed}</li>')
        return self.OL_STYLE.format(items='\n'.join(items_html))


def convert_markdown_to_wechat(markdown_content):
    """转换Markdown为微信公众号HTML"""
    converter = WeChatHTMLConverter()
    return converter.convert(markdown_content)


if __name__ == "__main__":
    # 测试
    test_md = """
# 测试标题

这是一个**粗体**和*斜体*的测试。

## 代码块测试

```python
def hello():
    print("Hello, World!")
```

## 表格测试

| 名称 | 类型 | 说明 |
|------|------|------|
| 数据1 | 字符串 | 测试数据 |
| 数据2 | 数字 | 123 |

## 引用测试

> 这是一个引用块
> 可以多行

## 列表测试

- 项目1
- 项目2
- 项目3

---

行内代码：`print("hello")`
"""
    
    html = convert_markdown_to_wechat(test_md)
    print(html)
