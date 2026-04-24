# wechat-article-auto 使用示例

## 基本用法

### 1. 完整发布流程（推荐）
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md
```

### 2. 指定作者
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --author "三页札记"
```

### 3. 自定义摘要
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --digest "这是一篇关于技术的文章"
```

### 4. 只生成封面
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --cover-only
```

### 5. 跳过去AI化
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --no-deai
```

### 6. 只去AI化，不上传
```bash
python "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto\tools\publish.py" 文章.md --no-cover
```

## 测试和验证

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

## 输出文件

脚本会在文章同目录下生成：
- `文章_deai.md` — 去AI化后的文章
- `文章_cover.png` — 生成的封面图

## 注意事项

1. **标题限制**：最多14字节（GBK编码），约7个汉字，超出会自动截断
2. **摘要限制**：最多120字节（GBK编码），约60个汉字，超出会自动截断
3. **封面图**：900×500像素，科技感设计
4. **去AI化**：自动删除模板化连接词，拆分长段落

## 故障排除

### 问题1：依赖缺失
```bash
pip install requests Pillow
```

### 问题2：配置错误
运行 `validate_config.py` 检查配置

### 问题3：API调用失败
检查网络连接和微信公众号配置

## 更新日志

查看 `VERSION.md` 了解最新更新
查看 `CHANGELOG.md` 了解详细变更记录
