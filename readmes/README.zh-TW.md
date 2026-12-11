# fish-drama3-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，用 Fish Audio Drama 3 和 [audio.cpp](https://github.com/0xShug0/audio.cpp) 在本機替遊戲對白、旁白和其他文字配音。

## 功能

- 離線產生語音，可用內建聲音或複製的聲音，並支援 `[happy]` 這類情緒標籤。
- 批次處理台詞，記錄每次的 seed 方便重錄，也可以用 Whisper 檢查唸出的字。
- 預設輸出 WAV 和 MP3，可選 OGG 和瀏覽器試聽頁。

## 安裝

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**或請你的 agent 安裝**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

只給單一專案用的話，clone 到專案裡的 `.claude/skills/fish-drama3-tts` 或 `.agents/skills/fish-drama3-tts`。找不到 skill 就重新啟動 agent。

安裝需要 Linux x86-64 或 macOS、Python 3.9+、`git`、`ffmpeg`、`ffprobe` 和 [uv](https://docs.astral.sh/uv/)。編譯 audio.cpp 需要 `cmake` 和 C++ 編譯器，Vulkan 還需要 `glslc`，Metal 需要 Xcode Command Line Tools。

## 使用方式

先跑 `doctor`。需要安裝時，先看過安裝計畫再同意。

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say 歡迎來到月球基地酒吧。想喝點什麼？
/fish-drama3-tts say [whispering] 守衛睡著了，跟我來，3 個版本
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** （或用 `/skills` 選擇 skill）
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say 歡迎來到月球基地酒吧。想喝點什麼？
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### 或直接用說的

```
用 Drama 3 唸這句：「歡迎來到月球基地酒吧。想喝點什麼？」
用 me.wav 複製我的聲音，說「修正檔已經上線，快去更新。」
lines.json 每一句都配音，各 3 個版本，輸出 Godot 用的 ogg
```

| 子指令 | 用途 |
|---|---|
| `doctor` | 檢查硬體、記憶體、磁碟、工具和已安裝的檔案 |
| `setup` | 規劃安裝內容，經你同意後安裝 |
| `say` | 使用內建聲音 |
| `clone` | 使用參考錄音裡的聲音 |
| `transcribe` | 用 Whisper 產生參考錄音逐字稿的草稿 |
| `codex-rule` | 印出讓 Codex 存取 GPU 的規則 |

輸出放在 `./fish-drama3-tts-output/<time>-<name>/`：`<id>-seed<seed>.wav` / `.mp3`，原始檔在 `raw/`，設定和耗時在 `manifest.json`，各版本和文字在 `index.html`。後製會修掉靜音、加 30 ms 淡出，並把響度調到 −16 LUFS、44.1 kHz。

## 硬體

Vulkan 支援 Intel 和 AMD 顯示晶片，包含內顯。CUDA 支援 NVIDIA。Metal 支援 Apple Silicon 或 Intel 的 macOS；Drama 3 一步一步解碼音訊，在 Metal 上比較慢。詳見[量化版本大小、記憶體需求和耗時](../references/hardware.md)，以及[在 Codex 裡存取 GPU](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

- 選擇內建聲音。內建聲音只有一個。
- 沒有一字不差的參考逐字稿就複製聲音。
- 在 [Community License](../references/license.md) 下提供自助式的正式 TTS 服務。

## 相關文章

- 模型實測：[Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 授權

這個 skill 採用 [MIT 授權](../LICENSE)。模型和產生的語音請遵守 [Fish Audio Community License](../references/license.md)。[GGUF 授權](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE)。

## 作者的其他內容

15 種語言的遊戲開發與 AI 文章。<https://terryl.in/zh-tw/blog>
