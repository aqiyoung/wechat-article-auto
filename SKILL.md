---
name: wechat-article-auto
description: 微信公众号自动化发布工具。一键完成：去AI化润色 → HTML美化 → 封面图生成 → 上传草稿箱。支持6种封面风格，自动添加emoji装饰。
version: 2.1.0
last_updated: 2026-04-24
---

# 微信公众号自动化发布工具 ✨

一键完成：**去AI化润色** → **HTML美化** → **封面图生成** → **上传草稿箱**

## 快速使用

```bash
python scripts/publish_v2.py 文章.md
```

### 完整参数

```bash
python scripts/publish_v2.py 文章.md --author "三页札记" --digest "文章摘要" --style tech --cover-style tech
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `article` | Markdown文章路径 | 必填 |
| `--author` | 作者名 | 从config读取 |
| `--digest` | 文章摘要 | 自动提取 |
| `--style` | 润色风格 | tech |
| `--cover-style` | 封面风格 | tech |
| `--no-deai` | 跳过去AI化 | 否 |
| `--no-cover` | 跳过封面生成 | 否 |
| `--cover-only` | 只生成封面 | 否 |

## 自动化流程

### 1. 去AI化润色 🎨
自动处理：
- 替换书面表达："因此→所以"、"然而→但是"、"具有重要意义→很重要"
- 删除AI痕迹词汇："首先/其次/最后/综上所述/不可否认/显而易见"
- 随机添加口语化表达和情感词
- 跳过代码块和表格（不破坏技术内容）

### 2. HTML美化 📄
自动生成精美HTML页面：
- 渐变色头部背景
- 带emoji的标题（📌、🔹、💡）
- 美化代码块、表格、引用块
- 响应式设计，支持手机阅读
- 自动计算阅读时间

### 3. 封面图生成 🖼️
支持6种风格：

| 风格 | 代码 | 特点 |
|------|------|------|
| 科技感 | `tech` | 深蓝渐变 + 红色点缀 🚀 |
| 海洋风 | `ocean` | 蓝绿渐变 + 青色点缀 🌊 |
| 日落 | `sunset` | 橙红渐变 + 金色点缀 🌅 |
| 森林 | `forest` | 绿色渐变 + 浅绿点缀 🌲 |
| 暗黑 | `dark` | 深灰渐变 + 红色点缀 🌙 |
| 紫韵 | `purple` | 紫色渐变 + 金色点缀 💜 |

封面特点：
- 900×500 高清尺寸
- 渐变背景 + 几何装饰
- 自动换行 + 阴影效果
- 角落装饰 + 粒子效果

### 4. 上传草稿箱 📤
- 自动转换Markdown为微信兼容HTML
- 上传封面图获取media_id
- 创建草稿并返回草稿ID

## 使用示例

### 完整发布（推荐）
```bash
# 一键完成所有步骤
python scripts/publish_v2.py "C:\Users\xa-hxb\miclaw\project\miclawfiles\2026-04-24\文章.md"
```

### 指定风格
```bash
# 科技风封面 + 故事风格润色
python scripts/publish_v2.py 文章.md --style story --cover-style ocean

# 观点评论风格 + 暗黑封面
python scripts/publish_v2.py 文章.md --style opinion --cover-style dark
```

### 只生成封面
```bash
python scripts/publish_v2.py 文章.md --cover-only --cover-style purple
```

### 跳过去AI化（已润色好的文章）
```bash
python scripts/publish_v2.py 文章.md --no-deai
```

### 自定义作者和摘要
```bash
python scripts/publish_v2.py 文章.md --author "笔名" --digest "这是一篇关于..."
```

## 输出文件

脚本会在文章同目录下生成：
- `文章_deai.md` — 去AI化后的文章
- `文章_html.txt` — 美化后的HTML（可直接粘贴到微信后台）
- `文章_cover.png` — 生成的封面图

## 依赖

- Python 3.6+
- Pillow（封面图生成）
- 微信公众号API配置（config.json）

## 注意事项

- 封面图字体依赖Windows系统字体（黑体/微软雅黑）
- 首次使用前确保config.json中已配置app_id和app_secret
- 去AI化处理会跳过代码块，不会破坏技术内容
- HTML美化后的文章可直接粘贴到微信公众号编辑器
