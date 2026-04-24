# GitHub 同步指南

## 当前状态
✅ Git仓库已初始化
✅ 所有文件已提交
❌ GitHub CLI (gh) 未安装
❌ 远程仓库未配置

## 方法1：使用GitHub网页界面（推荐）

### 步骤1：创建GitHub仓库
1. 访问 https://github.com/new
2. 仓库名称：`wechat-article-auto`
3. 描述：`微信公众号自动化发布工具 - 一键完成去AI化润色、封面生成、上传草稿`
4. 选择：**Public**（公开）或 **Private**（私有）
5. **不要**勾选 "Initialize this repository with a README"
6. 点击 "Create repository"

### 步骤2：获取仓库URL
创建完成后，GitHub会显示仓库地址，类似：
```
https://github.com/threely/wechat-article-auto.git
```

### 步骤3：添加远程仓库并推送
```bash
# 进入skill目录
cd "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto"

# 添加远程仓库（替换为你的实际仓库URL）
git remote add origin https://github.com/threely/wechat-article-auto.git

# 推送到GitHub
git push -u origin master
```

## 方法2：安装GitHub CLI

### 步骤1：安装GitHub CLI
1. 访问 https://cli.github.com/
2. 下载Windows版本
3. 安装并重启终端

### 步骤2：登录GitHub
```bash
gh auth login
```

### 步骤3：创建仓库并推送
```bash
cd "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto"
gh repo create wechat-article-auto --public --description "微信公众号自动化发布工具" --push
```

## 方法3：使用SSH（需要配置SSH密钥）

### 步骤1：配置SSH密钥
```bash
# 生成SSH密钥
ssh-keygen -t ed25519 -C "your_email@example.com"

# 启动ssh-agent
eval "$(ssh-agent -s)"

# 添加密钥
ssh-add ~/.ssh/id_ed25519

# 复制公钥到剪贴板
clip < ~/.ssh/id_ed25519.pub
```

### 步骤2：在GitHub添加SSH密钥
1. 访问 https://github.com/settings/keys
2. 点击 "New SSH key"
3. 粘贴公钥并保存

### 步骤3：使用SSH URL推送
```bash
cd "C:\Users\xa-hxb\AppData\Roaming\MiClaw\SKILLs\customs\wechat-article-auto"
git remote add origin git@github.com:threely/wechat-article-auto.git
git push -u origin master
```

## 验证同步成功

### 检查远程仓库
```bash
git remote -v
```

### 查看推送状态
```bash
git status
git log --oneline
```

### 访问GitHub仓库
打开浏览器访问：`https://github.com/threely/wechat-article-auto`

## 后续更新流程

### 修改代码后
```bash
# 添加修改
git add .

# 提交修改
git commit -m "描述你的修改"

# 推送到GitHub
git push
```

### 版本发布
```bash
# 创建标签
git tag -a v1.0.5 -m "版本1.0.5描述"

# 推送标签
git push origin v1.0.5
```

## 注意事项

1. **敏感信息**：config.json已添加到.gitignore，不会被上传
2. **大文件**：封面图等生成文件已排除
3. **编码**：Windows下可能有CRLF警告，不影响功能
4. **权限**：确保GitHub账户有推送权限

## 故障排除

### 推送失败
```bash
# 检查远程仓库
git remote -v

# 重新设置远程仓库
git remote set-url origin https://github.com/threely/wechat-article-auto.git

# 强制推送（谨慎使用）
git push -f origin master
```

### 认证失败
```bash
# 使用个人访问令牌
git remote set-url origin https://YOUR_TOKEN@github.com/threely/wechat-article-auto.git

# 或者配置凭证存储
git config --global credential.helper store
```

## 完成后的仓库结构

```
wechat-article-auto/
├── .gitignore
├── CHANGELOG.md
├── EXAMPLES.md
├── FINAL_GUIDE.md
├── FINAL_STATUS.md
├── GUIDE.md
├── README.md
├── SKILL.md
├── VERSION.md
├── config.json.example
├── demo.py
├── test_skill.py
├── tools/
│   ├── publish.py
│   └── wechat_api.py
└── validate_config.py
```

**现在你的skill已经准备好同步到GitHub了！**
