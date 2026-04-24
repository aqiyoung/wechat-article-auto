# wechat-article-auto 最终使用指南

## 🎯 核心原则
**所有微信公众号发布操作都通过skill完成，不再手动修复或重复解决问题**

## 🚀 一键发布（推荐）

```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 你的文章.md --author "你的笔名"
```

## 📋 完整功能列表

### 1. **去AI化润色**
- 自动删除模板化连接词（首先、其次、综上所述等）
- 拆分长段落，打破完美三段式
- 替换书面表达为口语化表达
- 跳过代码块、表格、标题等特殊格式

### 2. **封面图生成**
- 900×500像素科技感设计
- 自动适配标题文字（最长15字符）
- 渐变背景、网格、服务器图标、齿轮等元素
- 支持中文字体（黑体、微软雅黑）

### 3. **微信公众号上传**
- 自动获取access_token（有效期7200秒）
- 上传封面图获取media_id
- 转换Markdown为微信兼容HTML
- 自动截断超长标题（14字节GBK编码）
- 自动截断超长摘要（120字节GBK编码）
- 创建草稿箱文章

## 🔧 高级参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--author` | 作者名 | `--author "三页札记"` |
| `--digest` | 自定义摘要 | `--digest "这是一篇技术文章"` |
| `--no-deai` | 跳过去AI化 | `--no-deai` |
| `--no-cover` | 跳过封面生成 | `--no-cover` |
| `--cover-only` | 只生成封面 | `--cover-only` |

## 📁 输出文件

发布完成后会在文章同目录下生成：
- `文章_deai.md` — 去AI化后的文章
- `文章_cover.png` — 生成的封面图
- 微信公众号草稿箱中的草稿

## 🧪 故障排除

### 1. **运行测试脚本**
```bash
cd "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto"
python test_skill.py
```

### 2. **验证配置**
```bash
python validate_config.py
```

### 3. **查看文档**
- `README.md` — 完整主文档
- `EXAMPLES.md` — 使用示例
- `GUIDE.md` — 标准使用指南
- `VERSION.md` — 版本历史

## 📈 版本信息

- **当前版本**：1.0.4
- **最后更新**：2026-04-24
- **状态**：✅ 所有测试通过，功能完整

## 🔄 更新流程

当需要改进skill时：
1. **修改前**：运行 `test_skill.py` 确保当前功能正常
2. **修改后**：更新 `VERSION.md` 版本号，记录变更内容
3. **提交前**：再次运行 `test_skill.py` 验证修改没有破坏功能
4. **使用时**：直接调用skill，不再需要手动修复

## 🎉 使用示例

### 示例1：完整发布
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 我的技术文章.md --author "技术博主"
```

### 示例2：只生成封面
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 我的文章.md --cover-only
```

### 示例3：跳过去AI化
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 我的文章.md --no-deai --author "我的笔名"
```

## ✅ 最佳实践

1. **发布前检查**
   - 运行 `test_skill.py` 确保skill功能正常
   - 运行 `validate_config.py` 确保配置正确
   - 检查文章内容格式

2. **发布后验证**
   - 检查生成的文件（_deai.md, _cover.png）
   - 登录微信公众号后台查看草稿
   - 验证标题和摘要是否符合要求

3. **定期维护**
   - 定期运行测试脚本
   - 及时更新版本信息
   - 记录变更日志

## 🎯 总结

**记住：所有操作都通过skill完成，不再手动修复！**

- ✅ 使用标准命令发布文章
- ✅ 遇到问题先运行测试脚本
- ✅ 查阅内置文档解决问题
- ✅ 所有改进都同步到skill
- ✅ 保持版本管理和变更记录

**这样就能确保skill不断壮大，不再重复解决问题！**

---

**版本**：1.0.4 | **最后更新**：2026-04-24 | **状态**：✅ 正常运行 | **测试**：✅ 全部通过 | **GitHub**：✅ 已准备同步
