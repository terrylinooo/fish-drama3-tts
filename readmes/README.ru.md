# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex: локально озвучивает игровые диалоги, закадровый текст и другие тексты с помощью Fish Audio Drama 3 и [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Возможности

- Генерирует речь офлайн встроенным или клонированным голосом с тегами эмоций, например `[happy]`.
- Обрабатывает реплики пакетом, сохраняет seed для повторных дублей и при желании сверяет текст через Whisper.
- По умолчанию экспортирует WAV и MP3, дополнительно OGG и страницу прослушивания в браузере.

## Установка

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Или попросите агента**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Для одного проекта клонируйте в `.claude/skills/fish-drama3-tts` или `.agents/skills/fish-drama3-tts` внутри проекта. Если skill не виден, перезапустите агента.

Для установки нужны Linux x86-64 или macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` и [uv](https://docs.astral.sh/uv/). Для сборки audio.cpp нужны `cmake` и компилятор C++, для Vulkan ещё `glslc`, для Metal — Xcode Command Line Tools.

## Использование

Начните с `doctor`. Если нужна установка, просмотрите план перед тем, как её одобрить.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Добро пожаловать в бар лунной базы. Что вам налить?
/fish-drama3-tts say [whispering] Стража спит. Иди за мной, 3 версии
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (или выберите skill через `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Добро пожаловать в бар лунной базы. Что вам налить?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Или просто скажите

```
Прочитай эту реплику с Drama 3: «Добро пожаловать в бар лунной базы. Что вам налить?»
Клонируй мой голос из me.wav и скажи «Патч вышел, обновляйтесь.»
Озвучь каждую реплику из lines.json, по 3 версии, в ogg для Godot
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет железо, память, диск, инструменты и установленные файлы |
| `setup` | Составляет план установки и устанавливает после одобрения |
| `say` | Использует встроенный голос |
| `clone` | Использует голос из референсной записи |
| `transcribe` | Делает черновую расшифровку референса через Whisper |
| `codex-rule` | Выводит правило Codex для доступа к GPU |

Результат сохраняется в `./fish-drama3-tts-output/<time>-<name>/`: `<id>-seed<seed>.wav` / `.mp3`, исходники в `raw/`, параметры и время в `manifest.json`, дубли с текстом в `index.html`. Постобработка обрезает тишину, добавляет затухание 30 мс и выводит громкость на −16 LUFS при 44,1 кГц.

## Оборудование

Vulkan поддерживает графику Intel и AMD, включая встроенные GPU. CUDA поддерживает NVIDIA. Metal поддерживает macOS на Apple Silicon или Intel; на Metal Drama 3 работает медленно, потому что декодирует звук по одному шагу. См. [размеры квантований, требования к памяти и время](../references/hardware.md) и [доступ к GPU в Codex](../references/troubleshooting.md#gpu_not_visible).

## Чего он не умеет

- Выбирать среди встроенных голосов. Голос всего один.
- Клонировать без точной расшифровки референса.
- Предоставлять самообслуживаемый продакшн-сервис TTS по [Community License](../references/license.md).

## Статьи по теме

- Тест модели: [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Лицензия

Skill распространяется по [лицензии MIT](../LICENSE). Для модели и сгенерированной речи действует [Fish Audio Community License](../references/license.md). [Лицензия GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Ещё от автора

Статьи о разработке игр и ИИ на 15 языках. <https://terryl.in/ru/blog>
