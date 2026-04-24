# wechat-article-auto

微信公众号自动化发布工具。一键完成：**去AI化润色** → **封面图生成** → **上传草稿箱**。

## 🚀 快速开始

```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md
```

## 📋 功能特性

- ✅ **去AI化润色**：自动删除模板化连接词，拆分长段落
- ✅ **封面图生成**：900×500科技感封面，支持中文字体
- ✅ **上传草稿箱**：自动转换Markdown为微信兼容HTML
- ✅ **智能限制处理**：自动截断超长标题和摘要
- ✅ **配置验证**：内置配置检查和测试工具

## 📁 文件结构

```
wechat-article-auto/
├── SKILL.md              # 主文档（本文件）
├── VERSION.md            # 版本历史
├── CHANGELOG.md          # 变更记录
├── EXAMPLES.md           # 使用示例
├── config.json           # 微信公众号配置
├── test_skill.py         # 自动化测试脚本
├── validate_config.py    # 配置验证工具
└── tools/
    ├── publish.py        # 主发布脚本
    └── wechat_api.py     # 微信API封装
```

## 🔧 配置要求

### 1. 微信公众号配置
确保 `config.json` 包含：
```json
{
  "app_id": "你的微信公众号AppID",
  "app_secret": "你的微信公众号AppSecret",
  "default_author": "默认作者名（可选）",
  "default_thumb_media_id": "默认封面图media_id（可选）"
}
```

### 2. Python依赖
```bash
pip install requests Pillow
```

## 📖 使用示例

### 完整发布（推荐）
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --author "三页札记"
```

### 只生成封面
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --cover-only
```

### 跳过去AI化
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --no-deai
```

更多示例请查看 `EXAMPLES.md`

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
cd "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto"
python test_skill.py
```

### 验证配置
```bash
cd "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto"
python validate_config.py
```

## 📝 版本管理

- **当前版本**：1.0.2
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

## 📞 支持

如有问题，请查看：
1. `EXAMPLES.md` - 使用示例
2. `VERSION.md` - 版本历史
3. `CHANGELOG.md` - 详细变更记录
4. 运行 `test_skill.py` 进行故障诊断

## 📄 许可证

本skill为个人使用工具，请遵守微信公众号API使用条款。

---

**版本**：1.0.2 | **最后更新**：2026-04-24 | **状态**：✅ 正常运行
