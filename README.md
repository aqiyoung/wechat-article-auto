# 微信公众号自动化发布工具

一键完成：去AI化润色 → 封面图生成 → 上传草稿箱

## 功能特性

- **AI去味润色**：去除AI写作痕迹，让文章读起来像真人写的
- **封面图生成**：自动生成900×500封面图，支持自定义样式
- **一键发布**：自动上传到微信公众号草稿箱
- **多风格支持**：技术干货、故事叙事、观点评论三种风格

## 安装

### 1. 克隆仓库

```bash
git clone https://github.com/aqiyoung/wechat-article-auto.git
cd wechat-article-auto
```

### 2. 安装依赖

```bash
pip install requests Pillow
```

### 3. 配置

复制配置文件并填写微信公众号信息：

```bash
cp config/config.example.json config/config.json
```

编辑 `config/config.json`，填写：

```json
{
  "wechat": {
    "app_id": "你的AppID",
    "app_secret": "你的AppSecret",
    "default_author": "作者名"
  }
}
```

## 使用方法

### 命令行使用

```bash
# 基本用法
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md"

# 指定风格
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md" tech
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md" story
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md" opinion
```

### 作为模块使用

```python
from scripts.auto_polish_and_publish import WeChatAutoPublisher

# 创建实例
publisher = WeChatAutoPublisher()

# 处理文章
result = publisher.process_article(
    title="文章标题",
    content="文章内容",
    style="tech",  # tech, story, opinion
    generate_cover=True
)

if result["success"]:
    print(f"草稿ID: {result['draft_media_id']}")
```

## 润色风格

### tech（技术干货）
- 开门见山，先给结论
- 步骤清晰，代码可复制
- 加入踩坑记录和解决方案

### story（故事叙事）
- 场景化开头
- 情节推进有起伏
- 金句点睛

### opinion（观点评论）
- 明确立场，不模棱两可
- 论据充分，数据支撑
- 给出行动建议

## 配置说明

### 微信公众号配置

| 字段 | 说明 |
|------|------|
| `app_id` | 微信公众号AppID |
| `app_secret` | 微信公众号AppSecret |
| `default_author` | 默认作者名 |
| `content_source_url` | 原文链接 |
| `need_open_comment` | 是否开启评论 |
| `only_fans_can_comment` | 是否仅粉丝可评论 |

### 封面图配置

| 字段 | 说明 | 默认值 |
|------|------|--------|
| `width` | 宽度 | 900 |
| `height` | 高度 | 500 |
| `background_color` | 背景色 | #1a1a2e |
| `text_color` | 文字色 | #ffffff |
| `font_size` | 字号 | 48 |

## AI去味检查清单

润色后检查文章是否还有AI痕迹：

- [ ] 没有"首先/其次/最后/综上所述"等模板化连接词
- [ ] 没有过于完美的三段式结构
- [ ] 有具体的个人经历或观察
- [ ] 有情感词（惊喜、崩溃、感动、无语）
- [ ] 有口语化表达（"说白了..."、"你可能想不到..."）
- [ ] 长短句交错，不是每段都一样长
- [ ] 有适当的括号补充（（笑）、（别问我怎么知道的））

## 常见问题

### Q: 如何获取微信公众号的AppID和AppSecret？

1. 登录[微信公众平台](https://mp.weixin.qq.com/)
2. 进入 开发 → 基本配置
3. 复制 AppID 和 AppSecret

### Q: 封面图生成失败怎么办？

确保已安装Pillow库：

```bash
pip install Pillow
```

如果系统缺少中文字体，封面图可能显示方框。请安装中文字体：

- Windows：安装微软雅黑
- macOS：安装苹方字体
- Linux：`sudo apt install fonts-wqy-zenhei`

### Q: 上传图片到微信失败怎么办？

1. 检查IP是否在微信公众号白名单中
2. 检查AppID和AppSecret是否正确
3. 检查网络连接

## 项目结构

```
wechat-article-auto/
├── scripts/
│   └── auto_polish_and_publish.py  # 主脚本
├── config/
│   ├── config.example.json         # 配置示例
│   └── config.json                 # 实际配置（git忽略）
├── templates/                      # 模板文件
├── output/                         # 输出文件
├── requirements.txt                # 依赖
├── README.md                       # 说明文档
└── LICENSE                         # 许可证
```

## 许可证

MIT License

## 作者

aqiyoung

---

**提示**：本工具仅供学习交流使用，请遵守微信公众号使用规范。