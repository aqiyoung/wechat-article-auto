# 微信公众号自动化发布工具

一键完成：**去AI化润色** → **封面图生成** → **上传草稿箱**。

## 🚀 快速开始

```bash
# 基本用法
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md"

# 指定风格
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md" tech
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md" story
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md" opinion
```

## 📋 功能特性

- ✅ **去AI化润色**：自动删除模板化连接词，拆分长段落
- ✅ **封面图生成**：900×500科技感封面，支持中文字体
- ✅ **上传草稿箱**：自动转换Markdown为微信兼容HTML
- ✅ **智能限制处理**：自动截断超长标题和摘要
- ✅ **多风格支持**：技术干货、故事叙事、观点评论三种风格
- ✅ **配置验证**：内置配置检查和测试工具

## 📁 项目结构

```
wechat-article-auto/
├── scripts/
│   └── auto_polish_and_publish.py  # 主脚本
├── config/
│   ├── config.example.json         # 配置示例
│   └── config.json                 # 实际配置（git忽略）
├── templates/                      # 模板文件
├── output/                         # 输出文件
├── tools/                          # 工具脚本
│   ├── publish.py                  # 主发布脚本
│   └── wechat_api.py               # 微信API封装
├── SKILL.md                        # 主文档
├── VERSION.md                      # 版本历史
├── CHANGELOG.md                    # 变更记录
├── EXAMPLES.md                     # 使用示例
├── test_skill.py                   # 自动化测试脚本
├── validate_config.py              # 配置验证工具
├── LICENSE                         # 许可证
└── README.md                       # 本文件
```

## 🔧 配置要求

### 1. 微信公众号配置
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

### 2. Python依赖
```bash
pip install requests Pillow
```

## 📖 使用示例

### 完整发布（推荐）
```bash
python scripts/auto_polish_and_publish.py "文章标题" "内容文件.md"
```

### 只生成封面
```bash
python tools/publish.py 文章.md --cover-only
```

### 跳过去AI化
```bash
python tools/publish.py 文章.md --no-deai
```

更多示例请查看 `EXAMPLES.md`

## 🎨 润色风格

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

## ⚙️ 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `article` | Markdown文章路径 | 必填 |
| `--author` | 作者名 | 三页札记 |
| `--digest` | 文章摘要 | 从文章>引用中提取 |
| `--no-deai` | 跳过去AI化 | 否 |
| `--no-cover` | 跳过封面生成 | 否 |
| `--cover-only` | 只生成封面 | 否 |

## 📏 限制说明

- **标题限制**：最多14字节（GBK编码），约7个汉字，超出会自动截断
- **摘要限制**：最多120字节（GBK编码），约60个汉字，超出会自动截断
- **封面图**：900×500像素，科技感设计
- **去AI化**：自动删除模板化连接词，拆分长段落

## 🧪 测试和验证

### 运行测试脚本
```bash
python test_skill.py
```

### 验证配置
```bash
python validate_config.py
```

## 📝 版本管理

- **当前版本**：2.1.0
- **最后更新**：2026-04-24
- **版本历史**：查看 `VERSION.md`
- **变更记录**：查看 `CHANGELOG.md`

## 🔄 更新流程

1. **修改前**：运行 `test_skill.py` 确保当前功能正常
2. **修改后**：更新 `VERSION.md` 版本号，记录变更内容
3. **提交前**：再次运行 `test_skill.py` 验证修改没有破坏功能
4. **使用时**：直接调用skill，不再需要手动修复

## 🐛 故障排除

### 问题1：依赖缺失
```bash
pip install requests Pillow
```

### 问题2：配置错误
运行 `validate_config.py` 检查配置

### 问题3：API调用失败
检查网络连接和微信公众号配置

### 问题4：编码问题
确保文件使用UTF-8编码保存

### 问题5：封面图生成失败
确保系统安装了中文字体：
- Windows：安装微软雅黑
- macOS：安装苹方字体
- Linux：`sudo apt install fonts-wqy-zenhei`

## 📞 支持

如有问题，请查看：
1. `EXAMPLES.md` - 使用示例
2. `VERSION.md` - 版本历史
3. `CHANGELOG.md` - 详细变更记录
4. 运行 `test_skill.py` 进行故障诊断

## 📄 许可证

MIT License

本skill为个人使用工具，请遵守微信公众号API使用条款。

---

**版本**：2.1.0 | **最后更新**：2026-04-24 | **状态**：✅ 正常运行 | **GitHub**：✅ 已同步
