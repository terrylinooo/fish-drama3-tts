# fish-drama3-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial Claude Code and Codex skill for voicing game dialogue, narration, and other text locally with Fish Audio Drama 3 and [audio.cpp](https://github.com/0xShug0/audio.cpp).

## What it does

- Generates speech offline with a built-in or cloned voice and emotion tags such as `[happy]`.
- Batches lines, records seeds for retakes, and optionally checks the words with Whisper.
- Exports WAV and MP3 by default, with optional OGG and a browser preview.

## Install

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Or ask your agent**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

For one project, clone into `.claude/skills/fish-drama3-tts` or `.agents/skills/fish-drama3-tts` inside it. Restart the agent if the skill is missing.

Setup requires Linux x86-64 or macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe`, and [uv](https://docs.astral.sh/uv/). Building audio.cpp needs `cmake` and a C++ compiler. Vulkan also needs `glslc`; Metal needs the Xcode Command Line Tools.

## Use

Start with `doctor`. If setup is needed, review the plan before approving installation.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Welcome to the moon base bar. What can I get you?
/fish-drama3-tts say [whispering] The guards are asleep. Follow me, 3 versions
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (or select the skill with `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Welcome to the moon base bar. What can I get you?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Or just say it

```
Read this line with Drama 3: "Welcome to the moon base bar. What can I get you?"
Clone my voice from me.wav and say "The patch is live, go update."
Voice every line in lines.json, 3 versions each, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Checks hardware, memory, disk, tools, and installed files |
| `setup` | Plans installation, then installs with approval |
| `say` | Uses the built-in voice |
| `clone` | Uses a voice from a reference recording |
| `transcribe` | Drafts the reference transcript with Whisper |
| `codex-rule` | Prints a Codex rule for GPU access |

Output goes to `./fish-drama3-tts-output/<time>-<name>/` with `<id>-seed<seed>.wav` / `.mp3`, originals in `raw/`, settings and timings in `manifest.json`, and takes with text in `index.html`. Post-processing trims silence, adds a 30 ms fade-out, and targets −16 LUFS at 44.1 kHz.

## Hardware

Vulkan supports Intel and AMD graphics, including integrated GPUs. CUDA supports NVIDIA. Metal supports macOS on Apple Silicon or Intel; Drama 3 is slow on Metal because it decodes one audio step at a time. See [quant sizes, memory requirements, and timings](references/hardware.md) and [GPU access in Codex](references/troubleshooting.md#gpu_not_visible).

## What it cannot do

- Choose among built-in voices. There is one.
- Clone without an exact reference transcript.
- Offer a self-serve production TTS service under the [Community License](references/license.md).

## Hands-on tests

- Hands-on test: [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

The skill is [MIT licensed](LICENSE). Follow the [Fish Audio Community License](references/license.md) for the model and generated speech. [GGUF license](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## More from the author

Game development and AI articles in 15 languages. <https://terryl.in/en/blog>
