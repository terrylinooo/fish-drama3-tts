# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill não oficial para Claude Code e Codex que dá voz localmente a diálogos de jogos, narrações e outros textos com Fish Audio Drama 3 e [audio.cpp](https://github.com/0xShug0/audio.cpp).

## O que faz

- Gera fala offline com a voz embutida ou uma voz clonada e tags de emoção como `[happy]`.
- Processa falas em lote, registra as seeds para refazer takes e, se quiser, confere o texto com o Whisper.
- Exporta WAV e MP3 por padrão, com OGG e uma prévia no navegador como opção.

## Instalação

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Ou peça ao seu agente**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Para um único projeto, clone em `.claude/skills/fish-drama3-tts` ou `.agents/skills/fish-drama3-tts` dentro dele. Reinicie o agente se a skill não aparecer.

A instalação exige Linux x86-64 ou macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` e [uv](https://docs.astral.sh/uv/). Compilar o audio.cpp exige `cmake` e um compilador C++. O Vulkan também exige `glslc`, e o Metal, as Xcode Command Line Tools.

## Uso

Comece com `doctor`. Se for preciso instalar, revise o plano antes de aprovar a instalação.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Bem-vindo ao bar da base lunar. O que vai querer?
/fish-drama3-tts say [whispering] Os guardas estão dormindo. Me siga, 3 versões
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (ou escolha a skill com `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Bem-vindo ao bar da base lunar. O que vai querer?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Ou simplesmente peça

```
Leia esta fala com o Drama 3: "Bem-vindo ao bar da base lunar. O que vai querer?"
Clone minha voz a partir de me.wav e diga "O patch saiu, vai atualizar."
Dê voz a cada fala de lines.json, 3 versões de cada, em ogg para o Godot
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica hardware, memória, disco, ferramentas e arquivos instalados |
| `setup` | Planeja a instalação e instala após aprovação |
| `say` | Usa a voz embutida |
| `clone` | Usa a voz de uma gravação de referência |
| `transcribe` | Gera um rascunho da transcrição de referência com o Whisper |
| `codex-rule` | Mostra uma regra do Codex para acesso à GPU |

A saída vai para `./fish-drama3-tts-output/<time>-<name>/`: `<id>-seed<seed>.wav` / `.mp3`, originais em `raw/`, configurações e tempos em `manifest.json` e os takes com texto em `index.html`. O pós-processamento corta silêncios, aplica um fade-out de 30 ms e mira −16 LUFS a 44,1 kHz.

## Hardware

O Vulkan suporta placas Intel e AMD, incluindo GPUs integradas. O CUDA suporta NVIDIA. O Metal suporta macOS em Apple Silicon ou Intel; o Drama 3 é lento no Metal porque decodifica o áudio passo a passo. Veja [tamanhos de quantização, memória necessária e tempos](../references/hardware.md) e [acesso à GPU no Codex](../references/troubleshooting.md#gpu_not_visible).

## O que não faz

- Escolher entre vozes embutidas. Só existe uma.
- Clonar sem uma transcrição exata da referência.
- Oferecer um serviço de TTS de produção self-service sob a [Community License](../references/license.md).

## Artigos relacionados

- Teste do modelo: [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## Licença

A skill usa a [licença MIT](../LICENSE). Para o modelo e a fala gerada, siga a [Fish Audio Community License](../references/license.md). [Licença do GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Mais do autor

Artigos sobre desenvolvimento de jogos e IA em 15 idiomas. <https://terryl.in/pt/blog>
