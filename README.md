# 🌍 字幕翻译工具 - 完整指南

使用阿里云百炼（通义千问）将视频字幕翻译成任意语言的完整解决方案。

---

## 目录

- [快速开始](#快速开始)
- [API Key 配置](#api-key-配置)
- [使用方法](#使用方法)
- [配置选项](#配置选项)
- [模型选择](#模型选择)
- [常见问题](#常见问题)
- [成本说明](#成本说明)
- [代码示例](#代码示例)

---

## 快速开始

### 1. 安装依赖

```bash
cd subtitle_translation
pip3 install -r requirements.txt
```

这将安装：
- `dashscope>=1.14.0` - 阿里云百炼 SDK
- `requests>=2.31.0` - HTTP 请求（备用）

### 2. 获取 API Key

访问 [阿里云百炼控制台](https://dashscope.console.aliyun.com/)：

1. 注册/登录阿里云账号
2. 开通 DashScope 服务（新用户通常有免费额度）
3. 点击「API-KEY 管理」
4. 创建新的 API Key（格式：`sk-xxxxxx`）
5. 复制并保存 API Key

### 3. 设置环境变量

```bash
# macOS / Linux
export DASHSCOPE_API_KEY='sk-your-api-key-here'

# 验证设置
echo $DASHSCOPE_API_KEY

# 永久设置（推荐）
echo 'export DASHSCOPE_API_KEY="sk-your-key"' >> ~/.zshrc
source ~/.zshrc
```

**Windows:**
```powershell
# PowerShell
$env:DASHSCOPE_API_KEY="sk-your-api-key-here"

# 永久设置
[System.Environment]::SetEnvironmentVariable('DASHSCOPE_API_KEY', 'sk-your-key', 'User')
```

### 4. 开始翻译

```bash
# 方式 1: 交互式工具（推荐）⭐
python3 translate_subtitle_interactive.py

# 方式 2: 快捷脚本
./translate.sh

# 方式 3: 命令行
python3 translate_subtitle.py "你的字幕.srt"

# 方式 4: 快速测试
./quick_test.sh
```

---

## API Key 配置

### 获取步骤详解

#### 第 1 步：注册阿里云

- 访问 https://www.aliyun.com/
- 点击「免费注册」
- 完成手机验证和实名认证

#### 第 2 步：开通百炼服务

- 访问 https://dashscope.console.aliyun.com/
- 首次访问会提示开通服务
- 点击「立即开通」
- 新用户通常有免费额度

#### 第 3 步：创建 API Key

- 进入控制台后，点击右上角「API-KEY 管理」
- 点击「创建新的 API-KEY」
- 输入名称（如：subtitle-translation）
- 复制生成的 API Key（格式：sk-xxxxxxxxxxxxxx）
- **重要**：保存好 API Key，只显示一次

### 配置方式

#### 方式 1: 环境变量（推荐）

**临时设置：**
```bash
export DASHSCOPE_API_KEY='sk-your-key'
```

**永久设置：**
```bash
# 添加到配置文件
echo 'export DASHSCOPE_API_KEY="sk-your-key"' >> ~/.zshrc
source ~/.zshrc
```

#### 方式 2: 手动输入

运行交互式工具时会提示输入：
```bash
python3 translate_subtitle_interactive.py
# 如果未设置环境变量，会提示手动输入 API Key
```

### 验证配置

```bash
# 检查环境变量
echo $DASHSCOPE_API_KEY

# 应该输出: sk-xxxxxxxxxxxxxx

# 运行快速测试
./quick_test.sh
```

---

## 使用方法

### 🎯 交互式翻译（推荐）

最简单友好的方式：

```bash
python3 translate_subtitle_interactive.py
```

**交互流程：**
1. 自动检查 API Key（可手动输入）
2. 选择要翻译的字幕文件
3. 选择源语言（英语/中文/日语等）
4. 选择目标语言
5. 选择输出模式（仅译文 / 双语字幕）
6. 确认后开始翻译
7. 显示实时进度和翻译结果

### 📝 命令行翻译

适合自动化和批处理：

```bash
# 基本用法
python3 translate_subtitle.py "video.srt"

# 指定完整路径
python3 translate_subtitle.py "/path/to/video.srt"

# 翻译多个文件
for file in *.srt; do
    python3 translate_subtitle.py "$file"
done
```

**默认配置：**
- 源语言：英语（en）
- 目标语言：中文（zh）
- 输出文件：原文件名_zh.srt

### ⚡ 快捷脚本

使用预配置脚本：

```bash
# 启动交互式工具
./translate.sh

# 快速测试
./quick_test.sh
```

### 📊 输出文件

**仅译文模式：**
```
输入: video.srt
输出: video_zh.srt
```

**双语字幕模式：**
```
输入: video.srt
输出: video_zh.srt（仅译文）
      video_zh_bilingual.srt（原文+译文）
```

**双语字幕格式示例：**
```srt
1
00:00:00,000 --> 00:00:03,000
Hello, welcome to the tutorial.
你好，欢迎来到教程。

2
00:00:03,000 --> 00:00:06,000
This is a subtitle translation tool.
这是一个字幕翻译工具。
```

---

## 配置选项

### 修改默认语言

编辑 `translate_subtitle.py` 文件底部：

```python
# 翻译配置
SOURCE_LANG = "en"      # 源语言: en/zh/ja/ko/fr/de/es/ru 等
TARGET_LANG = "zh"      # 目标语言: 同上
DELAY = 0.5             # API 请求间隔（秒）
```

### 支持的语言

| 语言 | 代码 | 语言 | 代码 |
|------|------|------|------|
| 英语 | `en` | 中文 | `zh` |
| 日语 | `ja` | 韩语 | `ko` |
| 法语 | `fr` | 德语 | `de` |
| 西班牙语 | `es` | 俄语 | `ru` |
| 葡萄牙语 | `pt` | 意大利语 | `it` |
| 阿拉伯语 | `ar` | 泰语 | `th` |
| 越南语 | `vi` | | |

### 调整翻译质量

在 `translate_subtitle.py` 的 `translate_with_dashscope` 函数中：

```python
response = dashscope.Generation.call(
    model=model,
    prompt=prompt,
    max_tokens=1500,       # 最大输出长度
    temperature=0.3,       # 0.0-1.0，控制随机性
    top_p=0.8,            # 0.0-1.0，控制多样性
)
```

**参数说明：**

| 参数 | 范围 | 推荐值 | 说明 |
|------|------|--------|------|
| **temperature** | 0.0-1.0 | 0.1-0.3 | 越低越保守，翻译更一致 |
| **top_p** | 0.0-1.0 | 0.8 | 控制采样范围 |
| **max_tokens** | 1-2000 | 1500 | 最大输出长度 |

### 调整请求间隔

避免 API 限流：

```python
DELAY = 0.5  # 默认 0.5 秒

# 遇到限流时增加
DELAY = 1.0  # 1 秒
DELAY = 2.0  # 2 秒
```

---

## 模型选择

### 可用模型

| 模型 | 特点 | 速度 | 质量 | 成本 | 推荐场景 |
|------|------|------|------|------|----------|
| **qwen-turbo** | 快速响应 | ⚡⚡⚡ | ⭐⭐⭐ | 💰 | 日常翻译 |
| **qwen-plus** | 平衡性能 | ⚡⚡ | ⭐⭐⭐⭐ | 💰💰 | **推荐** ⭐ |
| **qwen-max** | 最高质量 | ⚡ | ⭐⭐⭐⭐⭐ | 💰💰💰 | 专业翻译 |
| **qwen-long** | 超长文本 | ⚡⚡ | ⭐⭐⭐⭐ | 💰💰 | 长字幕 |

### 设置模型

#### 方式 1: 环境变量

```bash
export DASHSCOPE_MODEL='qwen-plus'
```

#### 方式 2: 修改脚本

编辑 `translate_subtitle.py`：

```python
def translate_with_dashscope(...):
    if model is None:
        model = os.getenv("DASHSCOPE_MODEL", "qwen-plus")  # 改这里
```

### 模型对比

**10分钟视频翻译测试：**

| 模型 | 耗时 | 成本 | 翻译质量 | 推荐指数 |
|------|------|------|----------|----------|
| qwen-turbo | ~2分钟 | ¥0.01 | 良好 | ⭐⭐⭐ |
| qwen-plus | ~3分钟 | ¥0.03 | 优秀 | ⭐⭐⭐⭐⭐ |
| qwen-max | ~5分钟 | ¥0.15 | 卓越 | ⭐⭐⭐⭐ |

---

## 常见问题

### Q1: InvalidApiKey 错误

**原因：** API Key 无效或格式错误

**解决：**
```bash
# 检查格式（应该是 sk- 开头）
echo $DASHSCOPE_API_KEY

# 重新设置
export DASHSCOPE_API_KEY='sk-your-correct-key'

# 或在控制台重新生成
# https://dashscope.console.aliyun.com/
```

### Q2: FlowExceeded 错误

**原因：** 请求过于频繁

**解决：**
```python
# 在 translate_subtitle.py 中增加延迟
DELAY = 1.0  # 改为 1 秒或更长
```

### Q3: QuotaExceeded 错误

**原因：** 余额不足或超出免费额度

**解决：**
- 登录控制台充值
- 查看账单和用量统计

### Q4: 翻译质量不满意

**解决方案：**

1. **切换到更高级的模型**
   ```bash
   export DASHSCOPE_MODEL='qwen-max'
   ```

2. **降低 temperature**
   ```python
   temperature=0.1  # 改为 0.1-0.2
   ```

3. **优化提示词**
   编辑 `translate_with_dashscope` 函数中的 prompt

### Q5: 安装 dashscope 失败

**解决：**
```bash
# 使用国内镜像
pip3 install -i https://pypi.tuna.tsinghua.edu.cn/simple dashscope

# 或升级 pip
pip3 install --upgrade pip
pip3 install dashscope

# 全局安装
pip3 install --break-system-packages dashscope
```

### Q6: 没有设置环境变量怎么办？

运行交互式工具会提示手动输入：
```bash
python3 translate_subtitle_interactive.py
# 会提示: 请输入阿里云百炼 API Key
```

### Q7: 如何批量翻译？

**方法 1: Shell 循环**
```bash
for file in *.srt; do
    python3 translate_subtitle.py "$file"
done
```

**方法 2: 使用代码**
查看 `example_translate.py` 中的批量示例

### Q8: 翻译速度慢怎么办？

**优化建议：**
1. 使用 qwen-turbo 模型（速度快）
2. 减小 DELAY 值（注意不要触发限流）
3. 检查网络连接

### Q9: 如何生成双语字幕？

使用交互式工具：
```bash
python3 translate_subtitle_interactive.py
# 选择输出模式: 2. 双语字幕
```

### Q10: 支持哪些字幕格式？

目前支持：
- ✅ SRT 格式（推荐）
- ❌ ASS/SSA 格式（不支持，需先转换为 SRT）
- ❌ VTT 格式（不支持，需先转换为 SRT）

---

## 成本说明

### 价格表

**按 Token 计费：**

| 模型 | 输入价格 | 输出价格 |
|------|----------|----------|
| qwen-turbo | ¥0.3 / 百万 tokens | ¥0.6 / 百万 tokens |
| qwen-plus | ¥0.8 / 百万 tokens | ¥2.0 / 百万 tokens |
| qwen-max | ¥4.0 / 百万 tokens | ¥12.0 / 百万 tokens |

*价格可能变动，请以官网为准*

### 成本估算

**示例：10分钟视频字幕**
- 字幕段数：约 150 段
- 输入 tokens：约 7,500
- 输出 tokens：约 7,500
- 总计：约 15,000 tokens

**各模型成本：**
- **qwen-turbo**: ≈ ¥0.01
- **qwen-plus**: ≈ ¥0.02 - ¥0.05
- **qwen-max**: ≈ ¥0.10 - ¥0.20

**30分钟视频字幕：**
- **qwen-turbo**: ≈ ¥0.03
- **qwen-plus**: ≈ ¥0.06 - ¥0.15
- **qwen-max**: ≈ ¥0.30 - ¥0.60

### 节省成本技巧

1. ✅ **先用 qwen-turbo 测试**，满意后再切换模型
2. ✅ **批量处理**时使用 qwen-turbo
3. ✅ **重要内容**才使用 qwen-max
4. ✅ **设置用量告警**，避免超支
5. ✅ **合并短字幕段**，减少 API 调用次数

### 免费额度

新用户通常有：
- 🎁 一定量的免费调用额度
- 🎁 体验期免费试用

具体额度请查看控制台。

---

## 代码示例

### 示例 1: 基本翻译

```python
from translate_subtitle import translate_subtitle_file
import os

# 设置 API Key
api_key = os.getenv("DASHSCOPE_API_KEY")

# 翻译字幕
output = translate_subtitle_file(
    input_file="video.srt",
    api_key=api_key,
    source_lang="en",
    target_lang="zh",
    delay=0.5
)

print(f"翻译完成: {output}")
```

### 示例 2: 批量翻译

```python
import os
from pathlib import Path
from translate_subtitle import translate_subtitle_file

api_key = os.getenv("DASHSCOPE_API_KEY")

# 获取所有 SRT 文件
srt_files = Path(".").glob("*.srt")

for srt_file in srt_files:
    print(f"正在翻译: {srt_file}")
    
    try:
        output = translate_subtitle_file(
            input_file=str(srt_file),
            api_key=api_key,
            source_lang="en",
            target_lang="zh",
            delay=0.5
        )
        print(f"✅ 完成: {output}")
    except Exception as e:
        print(f"❌ 失败: {e}")
```

### 示例 3: 生成双语字幕

```python
from translate_subtitle import (
    translate_subtitle_file,
    parse_srt_file,
    save_bilingual_srt
)
from pathlib import Path
import os

api_key = os.getenv("DASHSCOPE_API_KEY")

# 1. 翻译
translated_file = translate_subtitle_file(
    input_file="video.srt",
    api_key=api_key,
    source_lang="en",
    target_lang="zh"
)

# 2. 解析原文和译文
original_segments = parse_srt_file("video.srt")
translated_segments = parse_srt_file(translated_file)

# 3. 合并为双语字幕
for orig, trans in zip(original_segments, translated_segments):
    orig.translated_text = trans.text

# 4. 保存双语字幕
bilingual_file = Path("video_zh_bilingual.srt")
save_bilingual_srt(original_segments, bilingual_file)

print(f"双语字幕: {bilingual_file}")
```

### 示例 4: 多语言翻译

```python
import os
from translate_subtitle import translate_subtitle_file

api_key = os.getenv("DASHSCOPE_API_KEY")

# 语言对列表
language_pairs = [
    ("en", "zh", "英文→中文"),
    ("en", "ja", "英文→日文"),
    ("en", "ko", "英文→韩文"),
]

input_file = "video.srt"

for source, target, desc in language_pairs:
    print(f"\n正在翻译: {desc}")
    
    output = translate_subtitle_file(
        input_file=input_file,
        api_key=api_key,
        source_lang=source,
        target_lang=target,
        output_file=f"video_{target}.srt",
        delay=0.5
    )
    
    print(f"✅ 完成: {output}")
```

更多示例请查看 `example_translate.py` 文件。

---

## 主要功能

✅ **90+ 种语言** - 英语、中文、日语、韩语、法语等  
✅ **高质量翻译** - 阿里云通义千问驱动  
✅ **双语字幕** - 支持原文 + 译文模式  
✅ **批量处理** - 一次翻译多个字幕文件  
✅ **智能限流** - 自动控制 API 请求频率  
✅ **友好交互** - 中文界面 + Emoji 提示  
✅ **进度显示** - 实时显示翻译进度和百分比  
✅ **错误处理** - 完整的错误提示和处理  

---

## 技术特性

### SDK 双保险

1. **优先**: 使用 DashScope SDK（性能更好）
2. **备用**: SDK 不可用时自动降级到 HTTP API

### 智能翻译

- 保持原文语气和风格
- 确保翻译自然流畅
- 只输出翻译结果，无冗余解释

### 安全可靠

- UTF-8 编码支持多语言
- 失败时返回原文，不丢失数据
- 详细的错误日志

---

## 文件说明

### 核心脚本

- **`translate_subtitle.py`** - 命令行翻译工具
- **`translate_subtitle_interactive.py`** - 交互式翻译工具 ⭐
- **`example_translate.py`** - 代码使用示例

### 快捷脚本

- **`translate.sh`** - 快速启动脚本
- **`quick_test.sh`** - 快速测试脚本

### 配置文件

- **`requirements.txt`** - Python 依赖管理
- **`test_subtitle.srt`** - 测试用字幕文件
- **`.gitignore`** - Git 忽略规则

---

## 完整工作流程

### 场景：翻译 YouTube 视频字幕

```bash
# 1. 提取字幕（在主目录）
cd /path/to/youtube
python3 extract_subtitle.py "video.mp4"
# 输出: video.srt

# 2. 翻译字幕（在 subtitle_translation 目录）
cd subtitle_translation
export DASHSCOPE_API_KEY='sk-your-key'
python3 translate_subtitle_interactive.py ../video.srt
# 输出: video_zh.srt

# 3. 使用字幕
# 在视频播放器中加载 video_zh.srt
```

---

## 监控与管理

### 查看用量

1. 登录 [DashScope 控制台](https://dashscope.console.aliyun.com/)
2. 查看「用量统计」
3. 设置用量告警（推荐）

### 最佳实践

1. ✅ 先用小文件测试
2. ✅ 正式使用前检查余额
3. ✅ 设置每日用量上限
4. ✅ 定期检查账单
5. ✅ 重要内容人工校对
6. ✅ 备份原始字幕文件

---

## 相关链接

- **阿里云百炼官网**: https://www.aliyun.com/product/bailian
- **DashScope 控制台**: https://dashscope.console.aliyun.com/
- **API 文档**: https://help.aliyun.com/zh/dashscope/
- **SDK 文档**: https://help.aliyun.com/zh/dashscope/developer-reference/quick-start
- **定价说明**: https://help.aliyun.com/zh/dashscope/developer-reference/tongyi-thousand-questions-metering-and-billing
- **工单支持**: https://selfservice.console.aliyun.com/ticket/
- **字幕提取工具**: 返回上级目录查看 `extract_subtitle.py`

---

## 获取帮助

- **配置问题**: 查看本文档的 [API Key 配置](#api-key-配置) 部分
- **使用问题**: 查看 [常见问题](#常见问题) 部分
- **代码问题**: 查看 `example_translate.py` 示例
- **API 问题**: 访问 [DashScope 控制台](https://dashscope.console.aliyun.com/)

---

## 更新说明

**版本**: 2.0 (阿里云百炼版)  
**更新日期**: 2025-01-18

### 主要变更

- ✅ 迁移到阿里云百炼（DashScope）
- ✅ 支持通义千问系列模型
- ✅ 优化翻译质量和稳定性
- ✅ 完善文档和示例

### 从豆包迁移

如果你之前使用豆包 API：

1. 更新依赖：`pip3 install -r requirements.txt`
2. 更换 API Key：`export DASHSCOPE_API_KEY='sk-your-key'`
3. 使用方式完全相同，无需学习新命令

---

**祝你使用愉快！** 🚀

有问题欢迎反馈 ✉️
