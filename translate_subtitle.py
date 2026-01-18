#!/usr/bin/env python3
"""
字幕翻译工具
使用阿里云百炼（DashScope）将 SRT 字幕文件翻译成目标语言
"""

import os
import sys
import re
import time
import threading
from pathlib import Path
from typing import List, Dict, Tuple
import json

try:
    import dashscope
    USE_SDK = True
except ImportError:
    import requests
    USE_SDK = False


class ProgressIndicator:
    """进度指示器"""
    def __init__(self):
        self.running = False
        self.thread = None
        self.current = 0
        self.total = 0
    
    def start(self, total: int, message: str = "翻译中"):
        """启动进度动画"""
        self.running = True
        self.total = total
        self.current = 0
        self.thread = threading.Thread(target=self._animate, args=(message,))
        self.thread.daemon = True
        self.thread.start()
    
    def update(self, current: int):
        """更新进度"""
        self.current = current
    
    def stop(self):
        """停止进度动画"""
        self.running = False
        if self.thread:
            self.thread.join()
        print("\r" + " " * 100 + "\r", end="", flush=True)  # 清除行
    
    def _animate(self, message: str):
        """动画效果"""
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        idx = 0
        
        while self.running:
            if self.total > 0:
                percentage = (self.current / self.total) * 100
                print(f"\r🌍 {message}... {frames[idx]} [{self.current}/{self.total}] {percentage:.1f}%", end="", flush=True)
            else:
                print(f"\r🌍 {message}... {frames[idx]}", end="", flush=True)
            idx = (idx + 1) % len(frames)
            time.sleep(0.1)


class SubtitleSegment:
    """字幕段类"""
    def __init__(self, index: int, start_time: str, end_time: str, text: str):
        self.index = index
        self.start_time = start_time
        self.end_time = end_time
        self.text = text
        self.translated_text = ""
    
    def __str__(self):
        return f"{self.index}\n{self.start_time} --> {self.end_time}\n{self.text}\n"


def parse_srt_file(srt_path: str) -> List[SubtitleSegment]:
    """
    解析 SRT 字幕文件
    
    参数:
        srt_path: SRT 文件路径
        
    返回:
        字幕段列表
    """
    segments = []
    
    with open(srt_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 使用正则表达式解析 SRT 格式
    # 格式: 序号\n时间戳\n文本\n\n
    pattern = r'(\d+)\n(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})\n((?:.*(?:\n(?!\d+\n))?)*)'
    matches = re.finditer(pattern, content, re.MULTILINE)
    
    for match in matches:
        index = int(match.group(1))
        start_time = match.group(2)
        end_time = match.group(3)
        text = match.group(4).strip()
        
        segment = SubtitleSegment(index, start_time, end_time, text)
        segments.append(segment)
    
    return segments


def translate_with_dashscope(
    text: str,
    api_key: str,
    source_lang: str = "en",
    target_lang: str = "zh",
    model: str = None
) -> str:
    """
    使用阿里云百炼（DashScope）翻译文本
    
    参数:
        text: 要翻译的文本
        api_key: DashScope API Key
        source_lang: 源语言（如 'en', 'zh'）
        target_lang: 目标语言（如 'zh', 'en', 'ja', 'ko'）
        model: 模型名称（默认 qwen-plus）
        
    返回:
        翻译后的文本
    """
    # 构建翻译提示词
    lang_names = {
        'en': '英语',
        'zh': '中文',
        'ja': '日语',
        'ko': '韩语',
        'fr': '法语',
        'de': '德语',
        'es': '西班牙语',
        'ru': '俄语',
        'pt': '葡萄牙语',
        'it': '意大利语',
        'ar': '阿拉伯语',
        'th': '泰语',
        'vi': '越南语'
    }
    
    source_lang_name = lang_names.get(source_lang, source_lang)
    target_lang_name = lang_names.get(target_lang, target_lang)
    
    prompt = f"""请将以下{source_lang_name}文本翻译成{target_lang_name}。
要求：
1. 保持原文的意思和语气
2. 确保翻译自然流畅
3. 只输出翻译结果，不要添加任何解释

原文：
{text}"""
    
    # 使用环境变量或默认模型
    if model is None:
        model = os.getenv("DASHSCOPE_MODEL", "qwen-plus")
    
    try:
        if USE_SDK:
            # 使用 DashScope SDK
            dashscope.api_key = api_key
            
            response = dashscope.Generation.call(
                model=model,
                prompt=prompt,
                max_tokens=1500,
                temperature=0.3,
                top_p=0.8
            )
            
            if response.status_code == 200:
                translated_text = response.output.text.strip()
                return translated_text
            else:
                print(f"\n❌ API 请求失败: {response.code} - {response.message}")
                return text
        
        else:
            # 使用 HTTP API（备用方案）
            url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
            
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}"
            }
            
            payload = {
                "model": model,
                "input": {
                    "prompt": prompt
                },
                "parameters": {
                    "max_tokens": 1500,
                    "temperature": 0.3,
                    "top_p": 0.8
                }
            }
            
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            
            if result.get('output') and result['output'].get('text'):
                translated_text = result['output']['text'].strip()
                return translated_text
            else:
                print(f"\n❌ API 返回格式错误: {result}")
                return text
    
    except Exception as e:
        print(f"\n❌ 翻译失败: {e}")
        return text  # 失败时返回原文


def translate_subtitle_file(
    input_file: str,
    api_key: str,
    source_lang: str = "en",
    target_lang: str = "zh",
    output_file: str = None,
    batch_size: int = 1,
    delay: float = 0.5
) -> str:
    """
    翻译整个字幕文件
    
    参数:
        input_file: 输入的 SRT 文件路径
        api_key: DashScope API Key
        source_lang: 源语言
        target_lang: 目标语言
        output_file: 输出文件路径（默认为原文件名_目标语言.srt）
        batch_size: 每批翻译的段数（目前仅支持 1）
        delay: 请求间隔时间（秒），避免触发 API 限流
        
    返回:
        输出文件路径
    """
    input_path = Path(input_file)
    
    # 检查文件是否存在
    if not input_path.exists():
        print(f"❌ 错误: 找不到字幕文件 '{input_file}'")
        return None
    
    print(f"📄 正在读取字幕文件: {input_file}")
    
    # 解析 SRT 文件
    try:
        segments = parse_srt_file(input_file)
        print(f"✅ 成功解析 {len(segments)} 个字幕段")
    except Exception as e:
        print(f"❌ 解析字幕文件失败: {e}")
        return None
    
    if len(segments) == 0:
        print("❌ 错误: 字幕文件为空")
        return None
    
    # 生成输出文件名
    if output_file is None:
        output_file = f"{input_path.stem}_{target_lang}{input_path.suffix}"
        output_path = input_path.parent / output_file
    else:
        output_path = Path(output_file)
    
    print(f"🌍 开始翻译: {source_lang.upper()} → {target_lang.upper()}")
    print(f"🤖 使用阿里云百炼 (DashScope)")
    
    # 开始翻译
    progress = ProgressIndicator()
    progress.start(len(segments), "正在翻译字幕")
    
    try:
        for i, segment in enumerate(segments):
            # 翻译当前段
            segment.translated_text = translate_with_dashscope(
                segment.text,
                api_key,
                source_lang,
                target_lang
            )
            
            # 更新进度
            progress.update(i + 1)
            
            # 延迟，避免 API 限流
            if i < len(segments) - 1:  # 最后一个不需要延迟
                time.sleep(delay)
    
    finally:
        progress.stop()
    
    print(f"\n✅ 翻译完成！")
    
    # 保存翻译后的字幕
    print(f"💾 正在保存翻译结果...")
    save_translated_srt(segments, output_path)
    
    print(f"✅ 翻译后的字幕已保存到: {output_path}")
    print(f"📊 翻译段数: {len(segments)}")
    
    return str(output_path)


def save_translated_srt(segments: List[SubtitleSegment], output_file: Path):
    """
    保存翻译后的字幕为 SRT 格式
    
    参数:
        segments: 字幕段列表
        output_file: 输出文件路径
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        for segment in segments:
            f.write(f"{segment.index}\n")
            f.write(f"{segment.start_time} --> {segment.end_time}\n")
            f.write(f"{segment.translated_text}\n\n")


def save_bilingual_srt(segments: List[SubtitleSegment], output_file: Path):
    """
    保存双语字幕（原文 + 译文）
    
    参数:
        segments: 字幕段列表
        output_file: 输出文件路径
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        for segment in segments:
            f.write(f"{segment.index}\n")
            f.write(f"{segment.start_time} --> {segment.end_time}\n")
            f.write(f"{segment.text}\n")
            f.write(f"{segment.translated_text}\n\n")


if __name__ == "__main__":
    # 配置参数
    API_KEY = os.getenv("DASHSCOPE_API_KEY", "")  # 从环境变量获取 API Key
    
    if not API_KEY:
        print("❌ 错误: 请设置 DASHSCOPE_API_KEY 环境变量")
        print("   示例: export DASHSCOPE_API_KEY='your-api-key-here'")
        print("   获取 API Key: https://dashscope.console.aliyun.com/")
        sys.exit(1)
    
    # 默认字幕文件
    subtitle_file = "Figma/What is the Figma MCP server？.srt"
    
    # 如果命令行提供了字幕文件路径，使用命令行参数
    if len(sys.argv) > 1:
        subtitle_file = sys.argv[1]
    
    # 翻译配置
    SOURCE_LANG = "en"      # 源语言
    TARGET_LANG = "zh"      # 目标语言
    DELAY = 0.5             # API 请求间隔（秒）
    
    # 开始翻译
    output = translate_subtitle_file(
        input_file=subtitle_file,
        api_key=API_KEY,
        source_lang=SOURCE_LANG,
        target_lang=TARGET_LANG,
        delay=DELAY
    )
    
    if output:
        print(f"\n🎉 翻译任务完成！")
        print(f"📁 输出文件: {output}")
