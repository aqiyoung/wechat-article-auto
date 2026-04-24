# wechat-article-auto 使用指南

## 🎯 核心原则
**所有微信公众号发布操作都通过skill完成，不再手动修复或重复解决问题**

## 📋 标准使用流程

### 1. 准备工作
确保以下条件满足：
- [ ] config.json配置正确（运行 `python validate_config.py` 检查）
- [ ] Python依赖已安装（requests, Pillow）
- [ ] 网络连接正常
- [ ] 微信公众号API权限正常

### 2. 发布文章
```bash
# 标准发布流程（推荐）
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 你的文章.md --author "你的笔名"
```

### 3. 验证结果
发布完成后，检查：
- [ ] 封面图是否生成（文章_cover.png）
- [ ] 去AI化文章是否生成（文章_deai.md）
- [ ] 草稿ID是否返回
- [ ] 微信公众号草稿箱是否显示新草稿

## 🔧 故障排除标准流程

### 问题诊断步骤
1. **运行测试脚本**
   ```bash
   cd "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto"
   python test_skill.py
   ```

2. **验证配置**
   ```bash
   python validate_config.py
   ```

3. **检查依赖**
   ```bash
   pip list | findstr "requests Pillow"
   ```

4. **查看文档**
   - README.md - 主文档
   - EXAMPLES.md - 使用示例
   - VERSION.md - 版本信息

### 常见问题解决
| 问题 | 解决方案 |
|------|----------|
| 依赖缺失 | `pip install requests Pillow` |
| 配置错误 | 检查config.json，运行validate_config.py |
| API调用失败 | 检查网络，验证微信公众号权限 |
| 标题过长 | 自动截断，无需手动处理 |
| 编码问题 | 确保文件UTF-8编码 |

## 📈 版本管理

### 当前版本：1.0.3
- ✅ 完整文档体系
- ✅ 自动化测试
- ✅ 配置验证
- ✅ 智能限制处理
- ✅ 故障排除指南

### 更新流程
1. **修改前**：运行 `test_skill.py` 确保当前功能正常
2. **修改后**：更新 `VERSION.md` 版本号，记录变更内容
3. **提交前**：再次运行 `test_skill.py` 验证修改没有破坏功能
4. **使用时**：直接调用skill，不再需要手动修复

## 🚀 高级用法

### 批量发布
```bash
# 批量发布多个文件
for file in *.md; do
    python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" "$file" --author "你的笔名"
done
```

### 定时发布
```bash
# 使用系统定时任务
schtasks /create /tn "WeChatPublish" /tr "python \"C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py\" 文章.md" /sc daily /st 09:00
```

### 自定义配置
```json
{
  "app_id": "你的AppID",
  "app_secret": "你的AppSecret",
  "default_author": "你的笔名",
  "default_thumb_media_id": "默认封面ID",
  "content_format": "html",
  "auto_deai": true,
  "auto_cover": true
}
```

## 📞 支持资源

### 内置工具
- `test_skill.py` - 自动化测试
- `validate_config.py` - 配置验证
- `demo.py` - 使用演示

### 文档资源
- `README.md` - 主文档
- `EXAMPLES.md` - 使用示例
- `VERSION.md` - 版本历史
- `CHANGELOG.md` - 变更记录

### 外部资源
- 微信公众号后台：https://mp.weixin.qq.com/
- 微信公众号API文档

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

## 🎉 总结

**记住：所有操作都通过skill完成，不再手动修复！**

- ✅ 使用标准命令发布文章
- ✅ 遇到问题先运行测试脚本
- ✅ 查阅内置文档解决问题
- ✅ 所有改进都同步到skill
- ✅ 保持版本管理和变更记录

**这样就能确保skill不断壮大，不再重复解决问题！**
