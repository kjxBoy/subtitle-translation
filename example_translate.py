#!/usr/bin/env python3
"""
字幕翻译使用示例
演示如何在代码中使用翻译功能
"""

import os
from translate_subtitle import translate_subtitle_file, parse_srt_file, save_bilingual_srt


def example_basic_translation():
    """示例 1: 基本翻译"""
    print("=" * 60)
    print("示例 1: 基本翻译 (英文 → 中文)")
    print("=" * 60)
    
    api_key = os.getenv("DOUBAO_API_KEY", "your-api-key-here")
    input_file = "Figma/What is the Figma MCP server？.srt"
    
    # 执行翻译
    output = translate_subtitle_file(
        input_file=input_file,
        api_key=api_key,
        source_lang="en",
        target_lang="zh",
        delay=0.5
    )
    
    print(f"\n✅ 翻译完成: {output}")


def example_bilingual_subtitle():
    """示例 2: 生成双语字幕"""
    print("\n" + "=" * 60)
    print("示例 2: 生成双语字幕")
    print("=" * 60)
    
    api_key = os.getenv("DOUBAO_API_KEY", "your-api-key-here")
    input_file = "test.srt"
    
    # 1. 先翻译
    translated_file = translate_subtitle_file(
        input_file=input_file,
        api_key=api_key,
        source_lang="en",
        target_lang="zh"
    )
    
    if translated_file:
        # 2. 解析原文和译文
        original_segments = parse_srt_file(input_file)
        translated_segments = parse_srt_file(translated_file)
        
        # 3. 合并为双语字幕
        for orig, trans in zip(original_segments, translated_segments):
            orig.translated_text = trans.text
        
        # 4. 保存双语字幕
        from pathlib import Path
        bilingual_file = Path(input_file).stem + "_bilingual.srt"
        save_bilingual_srt(original_segments, Path(bilingual_file))
        
        print(f"\n✅ 双语字幕已保存: {bilingual_file}")


def example_batch_translation():
    """示例 3: 批量翻译多个文件"""
    print("\n" + "=" * 60)
    print("示例 3: 批量翻译")
    print("=" * 60)
    
    api_key = os.getenv("DOUBAO_API_KEY", "your-api-key-here")
    
    # 要翻译的文件列表
    files = [
        "video1.srt",
        "video2.srt",
        "video3.srt"
    ]
    
    for file in files:
        print(f"\n正在翻译: {file}")
        
        try:
            output = translate_subtitle_file(
                input_file=file,
                api_key=api_key,
                source_lang="en",
                target_lang="zh",
                delay=0.5
            )
            print(f"✅ 完成: {output}")
        
        except Exception as e:
            print(f"❌ 失败: {e}")
            continue


def example_custom_languages():
    """示例 4: 使用不同语言对"""
    print("\n" + "=" * 60)
    print("示例 4: 多语言翻译")
    print("=" * 60)
    
    api_key = os.getenv("DOUBAO_API_KEY", "your-api-key-here")
    input_file = "video.srt"
    
    # 语言对列表
    language_pairs = [
        ("en", "zh", "英文 → 中文"),
        ("en", "ja", "英文 → 日文"),
        ("en", "ko", "英文 → 韩文"),
        ("zh", "en", "中文 → 英文"),
    ]
    
    for source, target, desc in language_pairs:
        print(f"\n正在翻译: {desc}")
        
        try:
            output = translate_subtitle_file(
                input_file=input_file,
                api_key=api_key,
                source_lang=source,
                target_lang=target,
                output_file=f"video_{target}.srt",  # 自定义输出文件名
                delay=0.5
            )
            print(f"✅ 完成: {output}")
        
        except Exception as e:
            print(f"❌ 失败: {e}")
            continue


def example_with_error_handling():
    """示例 5: 完整的错误处理"""
    print("\n" + "=" * 60)
    print("示例 5: 带错误处理的翻译")
    print("=" * 60)
    
    api_key = os.getenv("DOUBAO_API_KEY")
    
    # 检查 API Key
    if not api_key:
        print("❌ 错误: 未设置 DOUBAO_API_KEY 环境变量")
        print("请运行: export DOUBAO_API_KEY='your-key'")
        return
    
    input_file = "test.srt"
    
    # 检查文件是否存在
    from pathlib import Path
    if not Path(input_file).exists():
        print(f"❌ 错误: 找不到文件 '{input_file}'")
        return
    
    try:
        # 尝试翻译
        output = translate_subtitle_file(
            input_file=input_file,
            api_key=api_key,
            source_lang="en",
            target_lang="zh",
            delay=0.5
        )
        
        if output:
            print(f"\n✅ 翻译成功: {output}")
            
            # 验证输出文件
            if Path(output).exists():
                size = Path(output).stat().st_size
                print(f"文件大小: {size / 1024:.1f} KB")
            else:
                print("⚠️  警告: 输出文件不存在")
        else:
            print("❌ 翻译失败")
    
    except FileNotFoundError as e:
        print(f"❌ 文件错误: {e}")
    
    except Exception as e:
        print(f"❌ 翻译失败: {e}")
        import traceback
        traceback.print_exc()


def main():
    """运行所有示例"""
    print("\n🌍 字幕翻译使用示例")
    print("=" * 60)
    print("\n请选择要运行的示例：")
    print("  1. 基本翻译")
    print("  2. 生成双语字幕")
    print("  3. 批量翻译")
    print("  4. 多语言翻译")
    print("  5. 带错误处理的翻译")
    print("  0. 运行所有示例")
    print("=" * 60)
    
    try:
        choice = input("\n请选择 (0-5): ").strip()
        
        if choice == "1":
            example_basic_translation()
        elif choice == "2":
            example_bilingual_subtitle()
        elif choice == "3":
            example_batch_translation()
        elif choice == "4":
            example_custom_languages()
        elif choice == "5":
            example_with_error_handling()
        elif choice == "0":
            example_basic_translation()
            example_bilingual_subtitle()
            example_batch_translation()
            example_custom_languages()
            example_with_error_handling()
        else:
            print("❌ 无效选择")
    
    except KeyboardInterrupt:
        print("\n\n👋 已取消")


if __name__ == "__main__":
    main()
