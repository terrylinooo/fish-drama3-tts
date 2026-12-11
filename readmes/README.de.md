# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex, der Spieldialoge, Erzähltexte und andere Texte lokal mit Fish Audio Drama 3 und [audio.cpp](https://github.com/0xShug0/audio.cpp) vertont.

## Funktionen

- Erzeugt Sprache offline mit der eingebauten oder einer geklonten Stimme und Emotions-Tags wie `[happy]`.
- Verarbeitet Zeilen im Stapel, speichert Seeds für neue Takes und prüft den Text optional mit Whisper.
- Exportiert standardmäßig WAV und MP3, optional OGG und eine Vorschau im Browser.

## Installation

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Oder deinen Agenten fragen**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Für ein einzelnes Projekt in `.claude/skills/fish-drama3-tts` oder `.agents/skills/fish-drama3-tts` innerhalb des Projekts klonen. Starte den Agenten neu, falls der Skill fehlt.

Das Setup braucht Linux x86-64 oder macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` und [uv](https://docs.astral.sh/uv/). Zum Bauen von audio.cpp brauchst du `cmake` und einen C++-Compiler, für Vulkan zusätzlich `glslc`, für Metal die Xcode Command Line Tools.

## Verwendung

Beginne mit `doctor`. Wenn ein Setup nötig ist, prüfe den Plan, bevor du die Installation freigibst.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Willkommen in der Bar der Mondbasis. Was darf's sein?
/fish-drama3-tts say [whispering] Die Wachen schlafen. Folge mir, 3 Versionen
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (oder den Skill mit `/skills` auswählen)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Willkommen in der Bar der Mondbasis. Was darf's sein?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Oder einfach sagen

```
Lies diese Zeile mit Drama 3: „Willkommen in der Bar der Mondbasis. Was darf's sein?“
Klone meine Stimme aus me.wav und sag „Der Patch ist live, jetzt updaten.“
Vertone jede Zeile in lines.json, je 3 Versionen, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft Hardware, Arbeitsspeicher, Festplatte, Tools und installierte Dateien |
| `setup` | Plant die Installation und installiert nach Freigabe |
| `say` | Nutzt die eingebaute Stimme |
| `clone` | Nutzt eine Stimme aus einer Referenzaufnahme |
| `transcribe` | Erstellt mit Whisper einen Entwurf des Referenztranskripts |
| `codex-rule` | Gibt eine Codex-Regel für den GPU-Zugriff aus |

Die Ausgabe landet in `./fish-drama3-tts-output/<time>-<name>/`: `<id>-seed<seed>.wav` / `.mp3`, Originale in `raw/`, Einstellungen und Laufzeiten in `manifest.json` und die Takes mit Text in `index.html`. Die Nachbearbeitung schneidet Stille ab, fügt ein 30-ms-Fade-out hinzu und zielt auf −16 LUFS bei 44,1 kHz.

## Hardware

Vulkan unterstützt Intel- und AMD-Grafik, auch integrierte GPUs. CUDA unterstützt NVIDIA. Metal unterstützt macOS auf Apple Silicon oder Intel; dort ist Drama 3 langsam, weil es das Audio Schritt für Schritt dekodiert. Siehe [Quant-Größen, Speicherbedarf und Laufzeiten](../references/hardware.md) und [GPU-Zugriff in Codex](../references/troubleshooting.md#gpu_not_visible).

## Was es nicht kann

- Zwischen eingebauten Stimmen wählen. Es gibt nur eine.
- Ohne exaktes Referenztranskript klonen.
- Unter der [Community License](../references/license.md) einen Self-Service-TTS-Dienst für den Produktivbetrieb anbieten.

## Verwandte Artikel

- Praxistest: [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Lizenz

Der Skill steht unter der [MIT-Lizenz](../LICENSE). Für das Modell und die erzeugte Sprache gilt die [Fish Audio Community License](../references/license.md). [GGUF-Lizenz](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Mehr vom Autor

Artikel über Spieleentwicklung und KI in 15 Sprachen. <https://terryl.in/de/blog>
