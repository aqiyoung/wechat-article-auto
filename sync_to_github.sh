#!/bin/bash
# wechat-article-auto GitHub同步脚本
# 使用方法: bash sync_to_github.sh [仓库URL]

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 函数定义
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查是否在正确的目录
check_directory() {
    if [ ! -f "SKILL.md" ] || [ ! -d "tools" ]; then
        print_error "请在wechat-article-auto skill目录中运行此脚本"
        print_info "当前目录: $(pwd)"
        exit 1
    fi
    print_success "目录检查通过"
}

# 检查Git状态
check_git_status() {
    print_info "检查Git状态..."
    
    if [ ! -d ".git" ]; then
        print_warning "Git仓库未初始化，正在初始化..."
        git init
        git add .
        git commit -m "初始版本 v1.0.4 - 微信公众号自动化发布工具"
    fi
    
    # 检查是否有未提交的更改
    if [ -n "$(git status --porcelain)" ]; then
        print_warning "发现未提交的更改，正在提交..."
        git add .
        git commit -m "更新: $(date '+%Y-%m-%d %H:%M:%S')"
    fi
    
    print_success "Git状态检查完成"
}

# 配置远程仓库
setup_remote() {
    local repo_url="$1"
    
    if [ -z "$repo_url" ]; then
        print_info "未提供仓库URL，请手动配置远程仓库"
        print_info "使用方法: $0 <仓库URL>"
        print_info "示例: $0 https://github.com/threely/wechat-article-auto.git"
        return 1
    fi
    
    # 检查是否已有远程仓库
    if git remote | grep -q "origin"; then
        print_warning "远程仓库origin已存在，正在更新URL..."
        git remote set-url origin "$repo_url"
    else
        print_info "添加远程仓库: $repo_url"
        git remote add origin "$repo_url"
    fi
    
    print_success "远程仓库配置完成"
}

# 推送到GitHub
push_to_github() {
    print_info "推送到GitHub..."
    
    # 检查远程仓库
    if ! git remote | grep -q "origin"; then
        print_error "远程仓库未配置，请先配置远程仓库"
        return 1
    fi
    
    # 推送到GitHub
    print_info "正在推送代码..."
    git push -u origin master
    
    print_success "代码推送完成！"
}

# 显示仓库信息
show_repo_info() {
    print_info "仓库信息:"
    echo "  本地目录: $(pwd)"
    echo "  Git状态: $(git status --porcelain | wc -l) 个未提交的更改"
    echo "  提交历史: $(git log --oneline | wc -l) 个提交"
    echo "  远程仓库: $(git remote get-url origin 2>/dev/null || echo '未配置')"
    echo "  最新提交: $(git log -1 --pretty=format:'%h - %s (%ci)')"
}

# 主函数
main() {
    echo "=========================================="
    echo "  wechat-article-auto GitHub同步脚本"
    echo "=========================================="
    echo ""
    
    # 获取脚本所在目录
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    cd "$SCRIPT_DIR"
    
    # 检查目录
    check_directory
    
    # 检查Git状态
    check_git_status
    
    # 配置远程仓库（如果提供了参数）
    if [ $# -gt 0 ]; then
        setup_remote "$1"
        push_to_github
    else
        print_info "未提供仓库URL，跳过远程仓库配置"
        print_info "如需配置远程仓库，请运行: $0 <仓库URL>"
    fi
    
    # 显示仓库信息
    echo ""
    show_repo_info
    
    echo ""
    print_success "同步脚本执行完成！"
    echo ""
    print_info "下一步操作:"
    echo "  1. 如果未配置远程仓库，请在GitHub创建仓库并运行:"
    echo "     $0 https://github.com/用户名/wechat-article-auto.git"
    echo "  2. 如果已配置远程仓库，代码已推送到GitHub"
    echo "  3. 访问GitHub仓库查看: https://github.com/用户名/wechat-article-auto"
}

# 运行主函数
main "$@"
