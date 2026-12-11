# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill non ufficiale per Claude Code e Codex che dà voce in locale a dialoghi di gioco, narrazioni e altri testi con Fish Audio Drama 3 e [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Cosa fa

- Genera parlato offline con la voce integrata o una voce clonata e tag di emozione come `[happy]`.
- Elabora le battute in batch, salva i seed per rifare le take e, se vuoi, controlla il testo con Whisper.
- Esporta WAV e MP3 di default, con OGG e un'anteprima nel browser come opzione.

## Installazione

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Oppure chiedilo al tuo agente**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Per un solo progetto, clona in `.claude/skills/fish-drama3-tts` o `.agents/skills/fish-drama3-tts` al suo interno. Riavvia l'agente se lo skill non compare.

L'installazione richiede Linux x86-64 o macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` e [uv](https://docs.astral.sh/uv/). Per compilare audio.cpp servono `cmake` e un compilatore C++. Vulkan richiede anche `glslc`, Metal gli Xcode Command Line Tools.

## Uso

Inizia con `doctor`. Se serve un'installazione, controlla il piano prima di approvarla.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Benvenuto al bar della base lunare. Cosa ti servo?
/fish-drama3-tts say [whispering] Le guardie dormono. Seguimi, 3 versioni
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (oppure scegli lo skill con `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Benvenuto al bar della base lunare. Cosa ti servo?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Oppure dillo e basta

```
Leggi questa battuta con Drama 3: "Benvenuto al bar della base lunare. Cosa ti servo?"
Clona la mia voce da me.wav e di' "La patch è online, aggiornate."
Dai voce a ogni battuta di lines.json, 3 versioni ciascuna, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla hardware, memoria, disco, strumenti e file installati |
| `setup` | Pianifica l'installazione e installa dopo l'approvazione |
| `say` | Usa la voce integrata |
| `clone` | Usa la voce di una registrazione di riferimento |
| `transcribe` | Crea una bozza della trascrizione di riferimento con Whisper |
| `codex-rule` | Stampa una regola di Codex per l'accesso alla GPU |

L'output va in `./fish-drama3-tts-output/<time>-<name>/`: `<id>-seed<seed>.wav` / `.mp3`, gli originali in `raw/`, impostazioni e tempi in `manifest.json` e le take con il testo in `index.html`. Il post-processing taglia i silenzi, aggiunge un fade-out di 30 ms e punta a −16 LUFS a 44,1 kHz.

## Hardware

Vulkan supporta la grafica Intel e AMD, comprese le GPU integrate. CUDA supporta NVIDIA. Metal supporta macOS su Apple Silicon o Intel; Drama 3 è lento su Metal perché decodifica l'audio un passo alla volta. Vedi [dimensioni delle quantizzazioni, memoria richiesta e tempi](../references/hardware.md) e [accesso alla GPU in Codex](../references/troubleshooting.md#gpu_not_visible).

## Cosa non fa

- Scegliere tra più voci integrate. Ce n'è una sola.
- Clonare senza una trascrizione esatta del riferimento.
- Offrire un servizio TTS di produzione self-service con la [Community License](../references/license.md).

## Articoli correlati

- Test del modello: [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Licenza

Lo skill è distribuito con [licenza MIT](../LICENSE). Per il modello e il parlato generato vale la [Fish Audio Community License](../references/license.md). [Licenza GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Altro dall'autore

Articoli su sviluppo di videogiochi e IA in 15 lingue. <https://terryl.in/it/blog>
