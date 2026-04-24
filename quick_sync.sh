#!/bin/bash
# wechat-article-auto 快速GitHub同步脚本
# 使用方法: bash quick_sync.sh

set -e

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=========================================="
echo "  wechat-article-auto 快速GitHub同步"
echo "=========================================="
echo ""

# 检查Git状态
print_info "检查Git状态..."
if [ -n "$(git status --porcelain)" ]; then
    print_info "发现未提交的更改，正在提交..."
    git add .
    git commit -m "更新: $(date '+%Y-%m-%d %H:%M:%S')"
fi

# 检查远程仓库
if git remote | grep -q "origin"; then
    REPO_URL=$(git remote get-url origin)
    print_info "远程仓库已配置: $REPO_URL"
    print_info "正在推送到GitHub..."
    git push -u origin master
    print_success "代码已推送到GitHub！"
else
    print_info "远程仓库未配置"
    echo ""
    echo "请按照以下步骤配置远程仓库："
    echo ""
    echo "1. 在GitHub创建仓库："
    echo "   访问: https://github.com/new"
    echo "   仓库名: wechat-article-auto"
    echo "   描述: 微信公众号自动化发布工具"
    echo ""
    echo "2. 复制仓库URL（类似：https://github.com/用户名/wechat-article-auto.git）"
    echo ""
    echo "3. 运行以下命令："
    echo "   cd \"$SCRIPT_DIR\""
    echo "   git remote add origin <你的仓库URL>"
    echo "   git push -u origin master"
    echo ""
    echo "4. 或者使用同步脚本："
    echo "   bash sync_to_github.sh <你的仓库URL>"
fi

echo ""
print_success "同步完成！"
