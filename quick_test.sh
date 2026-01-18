#!/bin/bash
# 快速测试脚本 - 测试字幕翻译功能

echo "🧪 字幕翻译功能快速测试"
echo "================================"
echo ""

# 检查 API Key
if [ -z "$DASHSCOPE_API_KEY" ]; then
    echo "⚠️  未设置 DASHSCOPE_API_KEY 环境变量"
    echo ""
    read -p "请输入阿里云百炼 API Key (或按 Ctrl+C 取消): " api_key
    
    if [ -z "$api_key" ]; then
        echo "❌ API Key 不能为空"
        exit 1
    fi
    
    export DASHSCOPE_API_KEY="$api_key"
    echo "✅ API Key 已设置（仅本次有效）"
    echo ""
fi

# 使用测试字幕文件
TEST_FILE="test_subtitle.srt"

if [ ! -f "$TEST_FILE" ]; then
    echo "❌ 找不到测试文件: $TEST_FILE"
    echo "请确保 test_subtitle.srt 存在"
    exit 1
fi

echo "📄 测试文件: $TEST_FILE"
echo "📁 当前目录: $(pwd)"
echo "🌍 翻译方向: 英语 → 中文"
echo "⏳ 预计耗时: 约 10-15 秒"
echo ""

read -p "按 Enter 开始测试..." 

echo ""
echo "🚀 开始翻译..."
echo ""

# 运行翻译
python3 translate_subtitle.py "$TEST_FILE"

# 检查结果
OUTPUT_FILE="test_subtitle_zh.srt"

if [ -f "$OUTPUT_FILE" ]; then
    echo ""
    echo "================================"
    echo "✅ 测试成功！"
    echo "================================"
    echo ""
    echo "📁 输出文件: $OUTPUT_FILE"
    echo ""
    echo "📝 翻译结果预览（前 3 段）:"
    echo "--------------------------------"
    head -n 12 "$OUTPUT_FILE"
    echo "--------------------------------"
    echo ""
    echo "💡 提示:"
    echo "  - 完整结果请查看: $OUTPUT_FILE"
    echo "  - 可以使用视频播放器验证字幕"
    echo "  - 详细文档: TRANSLATION_README.md"
    echo ""
else
    echo ""
    echo "❌ 测试失败 - 未生成输出文件"
    echo ""
    echo "可能的原因:"
    echo "  1. API Key 无效"
    echo "  2. 网络连接问题"
    echo "  3. API 配额不足"
    echo ""
    echo "请检查上方的错误信息"
fi
