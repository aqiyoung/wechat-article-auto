#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试HTML转换效果
"""

import sys
from pathlib import Path

# 添加脚本目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from wechat_html_converter import convert_markdown_to_wechat

# 测试内容
test_markdown = """
# 信创运维：那些年我们一起踩过的坑

说实话，做信创运维这几年，踩过的坑真不少。今天就来聊聊那些让我们崩溃的瞬间，以及怎么解决的。

## 兼容性问题：最头疼的噩梦

兼容性问题绝对是信创运维的第一大坑。国产CPU、国产操作系统、国产数据库，这些东西放在一起，鬼知道会出什么幺蛾子。

记得有一次，我们把业务系统迁移到飞腾CPU的服务器上，结果发现某个关键依赖库死活装不上。查了半天，原来是架构不兼容。你可能想不到，这个问题折腾了我们整整一周。

```bash
# 查看CPU架构
uname -m
# aarch64 - ARM架构

# 检查依赖库
ldd /usr/bin/myapp
# libxxx.so => not found
```

后来我们学聪明了，迁移之前先做兼容性测试。说白了，就是把所有依赖都列出来，一个一个验证。

## 性能优化：没有最好，只有更好

性能优化也是个大坑。国产硬件的性能和Intel/AMD还是有差距的，这就需要我们在软件层面做更多优化。

| 优化项 | 优化前 | 优化后 | 提升 |
|--------|--------|--------|------|
| 启动时间 | 45秒 | 12秒 | 73% |
| 内存占用 | 2GB | 800MB | 60% |
| 并发能力 | 100 QPS | 500 QPS | 400% |

> 这里有个坑：JVM参数在ARM架构上需要特殊配置，否则性能会大打折扣。

（别问我怎么知道的，调JVM参数调到凌晨三点）

## 安全配置：细节决定成败

安全配置绝对不能马虎。信创环境的安全要求比传统环境更高，稍有不慎就可能出问题。

**关键配置项：**

- 防火墙规则：只开放必要端口
- 用户权限：最小权限原则
- 日志审计：所有操作都要记录
- 加密传输：强制使用TLS 1.3

我们曾经因为一个配置文件的权限设置不当，导致整个系统被扫描出来漏洞。虽然没造成实际损失，但被安全团队批了一顿，脸都丢光了。

## 总结一下

信创运维这条路，虽然坑多，但走通了之后还是很有成就感的。关键是要有耐心，要有方法论，还要有团队协作。

记住这几点：
- 兼容性测试要提前做
- 性能优化要有数据支撑
- 安全配置要标准化
- 遇到问题不要慌，先冷静分析

---

希望这些经验对大家有帮助。如果你们也有踩坑经历，欢迎在评论区分享！

（血泪教训，都是钱换来的经验）
"""

# 转换
html = convert_markdown_to_wechat(test_markdown)

# 保存到文件
output_path = Path(__file__).parent.parent / "output" / "test_output.html"
output_path.parent.mkdir(exist_ok=True)

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>测试输出</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
            max-width: 720px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f7fa;
        }}
        .content {{
            background: white;
            padding: 40px;
            border-radius: 16px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }}
    </style>
</head>
<body>
    <div class="content">
        {html}
    </div>
</body>
</html>""")

print("Test output saved to:", output_path)
print("\nConversion preview (first 500 chars):")
print("-" * 50)
print(html[:500])
print("-" * 50)