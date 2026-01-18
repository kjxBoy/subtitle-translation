#!/bin/bash
# 字幕翻译快捷脚本

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# 检查是否设置了 API Key
if [ -z "$DASHSCOPE_API_KEY" ]; then
    echo "❌ 错误: 未设置 DASHSCOPE_API_KEY 环境变量"
    echo ""
    echo "请先设置 API Key:"
    echo "  export DASHSCOPE_API_KEY='your-api-key-here'"
    echo ""
    echo "获取 API Key: https://dashscope.console.aliyun.com/"
    echo ""
    echo "或者运行交互式工具手动输入:"
    echo "  python3 translate_subtitle_interactive.py"
    exit 1
fi

# 启动交互式翻译工具
python3 translate_subtitle_interactive.py "$@"
