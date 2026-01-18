#!/usr/bin/env python3
"""
交互式字幕翻译工具
使用阿里云百炼（DashScope）翻译 SRT 字幕文件
"""

import os
import sys
from pathlib import Path
from typing import List
from translate_subtitle import (
    translate_subtitle_file,
    parse_srt_file,
    save_bilingual_srt
)


def print_banner():
    """打印欢迎横幅"""
    banner = """
╔═══════════════════════════════════════════════╗
║   🌍 字幕翻译工具 - 阿里云百炼 AI 驱动        ║
║                                               ║
║     支持 90+ 种语言互译                        ║
║     通义千问高质量翻译                          ║
╚═══════════════════════════════════════════════╝
"""
    print(banner)


def get_srt_files(directory: Path) -> List[Path]:
    """
    获取目录中的所有 SRT 文件
    
    参数:
        directory: 目录路径
        
    返回:
        SRT 文件路径列表
    """
    if directory.is_file() and directory.suffix.lower() == '.srt':
        return [directory]
    
    return sorted(directory.glob("**/*.srt"))


def select_file(files: List[Path]) -> Path:
    """
    让用户选择要翻译的文件
    
    参数:
        files: 文件列表
        
    返回:
        选中的文件路径
    """
    if len(files) == 0:
        print("❌ 错误: 未找到任何 SRT 字幕文件")
        sys.exit(1)
    
    if len(files) == 1:
        return files[0]
    
    print(f"\n📁 找到 {len(files)} 个字幕文件：\n")
    
    for i, file in enumerate(files, 1):
        size_kb = file.stat().st_size / 1024
        try:
            segments = parse_srt_file(str(file))
            seg_count = len(segments)
            print(f"  {i}. {file.name}")
            print(f"     路径: {file.parent}")
            print(f"     大小: {size_kb:.1f} KB | 字幕段数: {seg_count}")
            print()
        except Exception:
            print(f"  {i}. {file.name}")
            print(f"     路径: {file.parent}")
            print(f"     大小: {size_kb:.1f} KB | ⚠️  无法解析")
            print()
    
    while True:
        try:
            choice = input("请选择要翻译的文件 (输入序号): ").strip()
            index = int(choice) - 1
            
            if 0 <= index < len(files):
                return files[index]
            else:
                print(f"❌ 请输入 1-{len(files)} 之间的数字")
        except ValueError:
            print("❌ 请输入有效的数字")
        except KeyboardInterrupt:
            print("\n\n👋 已取消操作")
            sys.exit(0)


def get_language_choice(prompt: str, default: str) -> str:
    """
    获取语言选择
    
    参数:
        prompt: 提示信息
        default: 默认值
        
    返回:
        语言代码
    """
    languages = {
        '1': ('zh', '中文'),
        '2': ('en', '英语'),
        '3': ('ja', '日语'),
        '4': ('ko', '韩语'),
        '5': ('fr', '法语'),
        '6': ('de', '德语'),
        '7': ('es', '西班牙语'),
        '8': ('ru', '俄语'),
    }
    
    print(f"\n{prompt}")
    print("─" * 40)
    for key, (code, name) in languages.items():
        marker = " ✓" if code == default else ""
        print(f"  {key}. {name} ({code}){marker}")
    print("  9. 其他（手动输入语言代码）")
    print("─" * 40)
    
    while True:
        try:
            choice = input(f"请选择 (直接回车使用默认): ").strip()
            
            if not choice:
                return default
            
            if choice in languages:
                return languages[choice][0]
            elif choice == '9':
                custom = input("请输入语言代码 (如 th, vi, ar): ").strip().lower()
                if custom:
                    return custom
                print("❌ 语言代码不能为空")
            else:
                print(f"❌ 请输入 1-9 之间的数字")
        
        except KeyboardInterrupt:
            print("\n\n👋 已取消操作")
            sys.exit(0)


def get_translation_mode() -> str:
    """
    获取翻译模式
    
    返回:
        翻译模式: 'single' 或 'bilingual'
    """
    print("\n📝 选择输出模式：")
    print("─" * 40)
    print("  1. 仅译文 (推荐)")
    print("  2. 双语字幕 (原文 + 译文)")
    print("─" * 40)
    
    while True:
        try:
            choice = input("请选择 (默认 1): ").strip() or "1"
            
            if choice == "1":
                return "single"
            elif choice == "2":
                return "bilingual"
            else:
                print("❌ 请输入 1 或 2")
        
        except KeyboardInterrupt:
            print("\n\n👋 已取消操作")
            sys.exit(0)


def confirm_translation(input_file: Path, source_lang: str, target_lang: str, mode: str) -> bool:
    """
    确认翻译参数
    
    返回:
        是否继续
    """
    print("\n" + "═" * 50)
    print("📋 翻译配置确认")
    print("═" * 50)
    print(f"  输入文件: {input_file.name}")
    print(f"  源语言:   {source_lang.upper()}")
    print(f"  目标语言: {target_lang.upper()}")
    print(f"  输出模式: {'双语字幕' if mode == 'bilingual' else '仅译文'}")
    
    try:
        segments = parse_srt_file(str(input_file))
        print(f"  字幕段数: {len(segments)}")
        
        # 估算成本和时间
        estimated_time = len(segments) * 0.8  # 每段约 0.8 秒
        mins = int(estimated_time / 60)
        secs = int(estimated_time % 60)
        print(f"  预计耗时: {mins} 分 {secs} 秒")
    except Exception:
        pass
    
    print("═" * 50)
    
    while True:
        try:
            confirm = input("\n是否开始翻译？(y/n, 默认 y): ").strip().lower() or 'y'
            
            if confirm in ['y', 'yes', '是']:
                return True
            elif confirm in ['n', 'no', '否']:
                return False
            else:
                print("❌ 请输入 y 或 n")
        
        except KeyboardInterrupt:
            print("\n\n👋 已取消操作")
            sys.exit(0)


def main():
    """主函数"""
    print_banner()
    
    # 1. 检查 API Key
    api_key = os.getenv("DASHSCOPE_API_KEY", "")
    
    if not api_key:
        print("❌ 错误: 未设置阿里云百炼 API Key\n")
        print("请按以下步骤设置：")
        print("  1. 获取 API Key: https://dashscope.console.aliyun.com/")
        print("  2. 设置环境变量:")
        print("     export DASHSCOPE_API_KEY='your-api-key-here'\n")
        
        # 提供手动输入选项
        try:
            manual_input = input("或者现在手动输入 API Key (直接回车退出): ").strip()
            if manual_input:
                api_key = manual_input
                print("✅ API Key 已设置（仅本次有效）\n")
            else:
                sys.exit(1)
        except KeyboardInterrupt:
            print("\n\n👋 已取消操作")
            sys.exit(0)
    else:
        print(f"✅ API Key 已配置: {api_key[:8]}...{api_key[-4:]}\n")
    
    # 2. 选择输入路径
    if len(sys.argv) > 1:
        input_path = Path(sys.argv[1])
    else:
        try:
            default_path = "."
            user_input = input(f"请输入字幕文件或目录路径 (默认 '.'): ").strip() or default_path
            input_path = Path(user_input).expanduser()
        except KeyboardInterrupt:
            print("\n\n👋 已取消操作")
            sys.exit(0)
    
    # 验证路径
    if not input_path.exists():
        print(f"❌ 错误: 路径不存在 '{input_path}'")
        sys.exit(1)
    
    # 3. 获取 SRT 文件列表
    srt_files = get_srt_files(input_path)
    
    # 4. 选择文件
    selected_file = select_file(srt_files)
    print(f"\n✅ 已选择: {selected_file.name}")
    
    # 5. 选择源语言
    source_lang = get_language_choice("🌍 选择源语言（字幕当前的语言）", "en")
    
    # 6. 选择目标语言
    target_lang = get_language_choice("🎯 选择目标语言（要翻译成的语言）", "zh")
    
    # 7. 选择输出模式
    mode = get_translation_mode()
    
    # 8. 确认并开始翻译
    if not confirm_translation(selected_file, source_lang, target_lang, mode):
        print("\n👋 已取消翻译")
        sys.exit(0)
    
    print("\n🚀 开始翻译...\n")
    
    # 9. 执行翻译
    try:
        output_file = translate_subtitle_file(
            input_file=str(selected_file),
            api_key=api_key,
            source_lang=source_lang,
            target_lang=target_lang,
            delay=0.5
        )
        
        # 10. 如果选择双语模式，生成双语字幕
        if mode == "bilingual" and output_file:
            print("\n📝 正在生成双语字幕...")
            
            # 重新解析原文和译文
            original_segments = parse_srt_file(str(selected_file))
            translated_segments = parse_srt_file(output_file)
            
            # 合并原文和译文
            for orig, trans in zip(original_segments, translated_segments):
                orig.translated_text = trans.text
            
            # 保存双语字幕
            bilingual_file = selected_file.parent / f"{selected_file.stem}_{target_lang}_bilingual.srt"
            save_bilingual_srt(original_segments, bilingual_file)
            
            print(f"✅ 双语字幕已保存到: {bilingual_file}")
        
        print("\n" + "═" * 50)
        print("🎉 翻译完成！")
        print("═" * 50)
        
        if output_file:
            print(f"\n📁 输出文件:")
            print(f"   {output_file}")
            if mode == "bilingual":
                print(f"   {bilingual_file}")
        
        print("\n💡 提示:")
        print("   - 建议人工校对翻译结果")
        print("   - 可使用视频播放器加载字幕预览效果")
        print("   - 如有问题请查看 TRANSLATION_README.md\n")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  翻译已中断")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n❌ 翻译失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
