# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，用 Fish Audio Drama 3 和 [audio.cpp](https://github.com/0xShug0/audio.cpp) 在本地为游戏对白、旁白和其他文本配音。

## 功能

- 离线生成语音，可用内置音色或克隆音色，支持 `[happy]` 这类情绪标签。
- 批量处理台词，记录每次的 seed 便于重录，还可以用 Whisper 校对读出的文字。
- 默认导出 WAV 和 MP3，可选 OGG 和浏览器试听页。

## 安装

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**或者让你的 agent 安装**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

只给单个项目用，就 clone 到项目里的 `.claude/skills/fish-drama3-tts` 或 `.agents/skills/fish-drama3-tts`。找不到 skill 时重启 agent。

安装需要 Linux x86-64 或 macOS、Python 3.9+、`git`、`ffmpeg`、`ffprobe` 和 [uv](https://docs.astral.sh/uv/)。编译 audio.cpp 需要 `cmake` 和 C++ 编译器，Vulkan 还需要 `glslc`，Metal 需要 Xcode Command Line Tools。

## 用法

先运行 `doctor`。需要安装时，先看安装计划再批准。

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say 欢迎来到月球基地酒吧。想喝点什么？
/fish-drama3-tts say [whispering] 守卫睡着了，跟我来，3 个版本
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** （或用 `/skills` 选择 skill）
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say 欢迎来到月球基地酒吧。想喝点什么？
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### 或者直接说

```
用 Drama 3 读这句：“欢迎来到月球基地酒吧。想喝点什么？”
用 me.wav 克隆我的声音，说“补丁已经上线，快去更新。”
给 lines.json 里的每一句配音，各 3 个版本，导出 Godot 用的 ogg
```

| 子命令 | 作用 |
|---|---|
| `doctor` | 检查硬件、内存、磁盘、工具和已安装的文件 |
| `setup` | 规划安装内容，批准后安装 |
| `say` | 使用内置音色 |
| `clone` | 使用参考录音中的声音 |
| `transcribe` | 用 Whisper 生成参考录音文本的草稿 |
| `codex-rule` | 输出让 Codex 访问 GPU 的规则 |

输出位于 `./fish-drama3-tts-output/<time>-<name>/`：`<id>-seed<seed>.wav` / `.mp3`，原始文件在 `raw/`，参数和耗时在 `manifest.json`，各版本及文本在 `index.html`。后期处理会裁掉静音、加 30 ms 淡出，并把响度调到 −16 LUFS、44.1 kHz。

## 硬件

Vulkan 支持 Intel 和 AMD 显卡，包括核显。CUDA 支持 NVIDIA。Metal 支持 Apple Silicon 或 Intel 的 macOS；Drama 3 逐步解码音频，在 Metal 上较慢。参见[量化版本大小、内存需求和耗时](../references/hardware.md)以及[在 Codex 中访问 GPU](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

- 选择内置音色。内置音色只有一个。
- 没有完全准确的参考文本就克隆声音。
- 在 [Community License](../references/license.md) 下提供自助式的生产级 TTS 服务。

## 相关文章

- 模型实测：[Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 许可证

本 skill 采用 [MIT 许可证](../LICENSE)。模型和生成的语音须遵守 [Fish Audio Community License](../references/license.md)。[GGUF 许可证](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE)。

## 作者的更多内容

15 种语言的游戏开发与 AI 文章。<https://terryl.in/zh-cn/blog>
