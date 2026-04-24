---
name: wechat-article-auto
description: 微信公众号自动化发布工具。一键完成：去AI化润色 → 封面图生成 → 上传草稿箱。适用于技术博主、自媒体创作者，将Markdown文章快速发布到微信公众号。
version: 1.0.4
last_updated: 2026-04-24
---

# 微信公众号自动化发布工具

一键完成：**去AI化润色** → **封面图生成** → **上传草稿箱**

## 快速使用

```bash
python tools/publish.py <文章路径>
```

### 完整参数

```bash
python tools/publish.py 文章.md --author "三页札记" --digest "文章摘要"
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `article` | Markdown文章路径 | 必填 |
| `--author` | 作者名 | 三页札记 |
| `--digest` | 文章摘要 | 从文章>引用中提取 |
| `--no-deai` | 跳过去AI化 | 否 |
| `--no-cover` | 跳过封面生成 | 否 |
| `--cover-only` | 只生成封面 | 否 |

## 自动化流程

### 1. 去AI化润色
自动处理：
- 删除模板化连接词（"首先/其次/最后/综上所述"）
- 替换书面表达（"因此→所以"、"然而→但是"、"具有重要意义→很重要"）
- 拆分过长段落（>200字自动拆分）
- 跳过代码块和表格（不破坏技术内容）

### 2. 封面图生成
- 900×500 科技感封面
- 自动使用黑体/微软雅黑中文字体
- 从文章标题提取显示文字
- 包含服务器、齿轮、代码符号等技术元素

### 3. 上传草稿箱
- 自动转换Markdown为微信兼容HTML
- 上传封面图获取media_id
- 创建草稿并返回草稿ID

## 使用示例

### 完整发布（推荐）
```bash
# 一键完成所有步骤
python tools/publish.py "C:\Users\xa-hxb\miclaw\project\miclawfiles\2026-04-24\文章.md"
```

### 只生成封面
```bash
python tools/publish.py 文章.md --cover-only
```

### 跳过去AI化（已润色好的文章）
```bash
python tools/publish.py 文章.md --no-deai
```

### 自定义作者和摘要
```bash
python tools/publish.py 文章.md --author "笔名" --digest "这是一篇关于..."
```

## 输出文件

脚本会在文章同目录下生成：
- `文章_deai.md` — 去AI化后的文章
- `文章_cover.png` — 生成的封面图

## 依赖

- Python 3.6+
- Pillow（封面图生成）
- 微信公众号API配置（config.json）

## 注意事项

- 封面图字体依赖Windows系统字体（黑体/微软雅黑）
- 首次使用前确保config.json中已配置app_id和app_secret
- 去AI化处理会跳过代码块和表格，不会破坏技术内容
- **标题限制**：最多14字节（GBK编码），约7个汉字，超出会自动截断
- **摘要限制**：最多120字节（GBK编码），约60个汉字，超出会自动截断
