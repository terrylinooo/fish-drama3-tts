# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill no oficial para Claude Code y Codex que pone voz en local a diálogos de juegos, narraciones y otros textos con Fish Audio Drama 3 y [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Qué hace

- Genera voz sin conexión con la voz integrada o una voz clonada, y con etiquetas de emoción como `[happy]`.
- Procesa líneas por lotes, guarda las seeds para repetir tomas y, si quieres, revisa el texto con Whisper.
- Exporta WAV y MP3 por defecto, con OGG y una vista previa en el navegador como opción.

## Instalación

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**O pídeselo a tu agente**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Para un solo proyecto, clona en `.claude/skills/fish-drama3-tts` o `.agents/skills/fish-drama3-tts` dentro del proyecto. Reinicia el agente si no aparece el skill.

La instalación requiere Linux x86-64 o macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` y [uv](https://docs.astral.sh/uv/). Compilar audio.cpp requiere `cmake` y un compilador de C++. Vulkan también requiere `glslc`, y Metal, las Xcode Command Line Tools.

## Uso

Empieza con `doctor`. Si hace falta instalar, revisa el plan antes de aprobar la instalación.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Bienvenido al bar de la base lunar. ¿Qué te sirvo?
/fish-drama3-tts say [whispering] Los guardias están dormidos. Sígueme, 3 versiones
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (o elige el skill con `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Bienvenido al bar de la base lunar. ¿Qué te sirvo?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### O simplemente dilo

```
Lee esta línea con Drama 3: "Bienvenido al bar de la base lunar. ¿Qué te sirvo?"
Clona mi voz a partir de me.wav y di "El parche ya está disponible, actualiza."
Pon voz a cada línea de lines.json, 3 versiones de cada una, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa hardware, memoria, disco, herramientas y archivos instalados |
| `setup` | Planifica la instalación e instala con tu aprobación |
| `say` | Usa la voz integrada |
| `clone` | Usa la voz de una grabación de referencia |
| `transcribe` | Genera un borrador de la transcripción de referencia con Whisper |
| `codex-rule` | Muestra una regla de Codex para acceder a la GPU |

La salida va a `./fish-drama3-tts-output/<time>-<name>/`: `<id>-seed<seed>.wav` / `.mp3`, los originales en `raw/`, la configuración y los tiempos en `manifest.json`, y las tomas con su texto en `index.html`. El posprocesado recorta los silencios, añade un fundido de salida de 30 ms y ajusta a −16 LUFS a 44,1 kHz.

## Hardware

Vulkan es compatible con gráficos Intel y AMD, incluidas las GPU integradas. CUDA es compatible con NVIDIA. Metal es compatible con macOS en Apple Silicon o Intel; Drama 3 es lento en Metal porque decodifica el audio paso a paso. Consulta [tamaños de cuantización, memoria necesaria y tiempos](../references/hardware.md) y [acceso a la GPU en Codex](../references/troubleshooting.md#gpu_not_visible).

## Qué no puede hacer

- Elegir entre voces integradas. Solo hay una.
- Clonar sin una transcripción exacta de la referencia.
- Ofrecer un servicio TTS de producción en autoservicio bajo la [Community License](../references/license.md).

## Artículos relacionados

- Prueba del modelo: [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Licencia

El skill tiene [licencia MIT](../LICENSE). Para el modelo y la voz generada, sigue la [Fish Audio Community License](../references/license.md). [Licencia de GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Más del autor

Artículos sobre desarrollo de videojuegos e IA en 15 idiomas. <https://terryl.in/es/blog>
