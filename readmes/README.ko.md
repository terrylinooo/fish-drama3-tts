# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Fish Audio Drama 3와 [audio.cpp](https://github.com/0xShug0/audio.cpp)로 게임 대사, 내레이션 등의 텍스트를 로컬에서 음성으로 만드는 비공식 Claude Code·Codex 스킬입니다.

## 기능

- 내장 음성이나 복제한 음성으로 오프라인에서 음성을 생성하며, `[happy]` 같은 감정 태그를 지원합니다.
- 대사를 일괄 처리하고, 재녹음을 위해 seed를 기록하며, 원하면 Whisper로 읽은 내용을 검사합니다.
- 기본으로 WAV와 MP3를 내보내며, OGG와 브라우저 미리듣기 페이지도 선택할 수 있습니다.

## 설치

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**또는 에이전트에게 요청**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

한 프로젝트에서만 쓰려면 프로젝트 안의 `.claude/skills/fish-drama3-tts` 또는 `.agents/skills/fish-drama3-tts`에 clone하세요. 스킬이 보이지 않으면 에이전트를 다시 시작하세요.

설치에는 Linux x86-64 또는 macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe`, [uv](https://docs.astral.sh/uv/)가 필요합니다. audio.cpp를 빌드하려면 `cmake`와 C++ 컴파일러가, Vulkan에는 `glslc`도, Metal에는 Xcode Command Line Tools가 필요합니다.

## 사용법

먼저 `doctor`를 실행하세요. 설치가 필요하면 계획을 확인한 뒤 설치를 승인하세요.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say 달 기지 바에 오신 걸 환영합니다. 뭘로 드릴까요?
/fish-drama3-tts say [whispering] 경비병들이 잠들었어. 따라와, 3가지 버전
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (또는 `/skills`로 스킬 선택)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say 달 기지 바에 오신 걸 환영합니다. 뭘로 드릴까요?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### 그냥 말로 해도 됩니다

```
Drama 3로 이 대사 읽어 줘: "달 기지 바에 오신 걸 환영합니다. 뭘로 드릴까요?"
me.wav로 내 목소리를 복제해서 "패치가 올라갔어, 업데이트해."라고 말해 줘
lines.json의 모든 대사를 각각 3가지 버전으로, Godot용 ogg로 만들어 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 하드웨어, 메모리, 디스크, 도구, 설치된 파일을 점검 |
| `setup` | 설치 계획을 세우고 승인 후 설치 |
| `say` | 내장 음성 사용 |
| `clone` | 참조 녹음의 음성 사용 |
| `transcribe` | Whisper로 참조 녹음 대본 초안 작성 |
| `codex-rule` | Codex에서 GPU에 접근하기 위한 규칙 출력 |

결과는 `./fish-drama3-tts-output/<time>-<name>/`에 저장됩니다. `<id>-seed<seed>.wav` / `.mp3`, 원본은 `raw/`, 설정과 소요 시간은 `manifest.json`, 테이크와 텍스트는 `index.html`에 있습니다. 후처리로 무음을 잘라내고 30 ms 페이드아웃을 넣은 뒤 −16 LUFS, 44.1 kHz로 맞춥니다.

## 하드웨어

Vulkan은 내장 GPU를 포함한 Intel과 AMD 그래픽을 지원합니다. CUDA는 NVIDIA를 지원합니다. Metal은 Apple Silicon 또는 Intel macOS를 지원합니다. Drama 3는 오디오를 한 단계씩 디코딩하므로 Metal에서는 느립니다. [양자화 크기, 메모리 요구량, 소요 시간](../references/hardware.md)과 [Codex에서 GPU 접근](../references/troubleshooting.md#gpu_not_visible)을 참고하세요.

## 할 수 없는 것

- 내장 음성 고르기. 내장 음성은 하나뿐입니다.
- 정확한 참조 대본 없이 음성 복제하기.
- [Community License](../references/license.md)로 셀프서비스형 프로덕션 TTS 서비스 제공하기.

## 관련 글

- 모델 실측: [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 라이선스

이 스킬은 [MIT 라이선스](../LICENSE)입니다. 모델과 생성된 음성은 [Fish Audio Community License](../references/license.md)를 따르세요. [GGUF 라이선스](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## 작성자의 다른 글

15개 언어로 쓴 게임 개발·AI 글. <https://terryl.in/ko/blog>
