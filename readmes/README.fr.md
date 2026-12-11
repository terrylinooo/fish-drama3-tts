# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill non officiel pour Claude Code et Codex qui donne voix en local aux dialogues de jeu, aux narrations et à tout autre texte avec Fish Audio Drama 3 et [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Fonctionnalités

- Génère la parole hors ligne avec la voix intégrée ou une voix clonée, et des balises d'émotion comme `[happy]`.
- Traite les répliques par lots, enregistre les seeds pour refaire une prise et peut vérifier le texte avec Whisper.
- Exporte en WAV et MP3 par défaut, avec OGG et une page d'écoute dans le navigateur en option.

## Installation

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Ou demandez à votre agent**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Pour un seul projet, clonez dans `.claude/skills/fish-drama3-tts` ou `.agents/skills/fish-drama3-tts` à l'intérieur du projet. Redémarrez l'agent si le skill n'apparaît pas.

L'installation nécessite Linux x86-64 ou macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` et [uv](https://docs.astral.sh/uv/). La compilation d'audio.cpp demande `cmake` et un compilateur C++. Vulkan demande aussi `glslc`, et Metal les Xcode Command Line Tools.

## Utilisation

Commencez par `doctor`. Si une installation est nécessaire, relisez le plan avant de l'approuver.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Bienvenue au bar de la base lunaire. Je vous sers quoi ?
/fish-drama3-tts say [whispering] Les gardes dorment. Suis-moi, 3 versions
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (ou choisissez le skill avec `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Bienvenue au bar de la base lunaire. Je vous sers quoi ?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Ou dites-le simplement

```
Lis cette réplique avec Drama 3 : « Bienvenue au bar de la base lunaire. Je vous sers quoi ? »
Clone ma voix à partir de me.wav et dis « Le patch est en ligne, allez mettre à jour. »
Double chaque réplique de lines.json, 3 versions chacune, en ogg pour Godot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le matériel, la mémoire, le disque, les outils et les fichiers installés |
| `setup` | Prépare l'installation, puis installe après approbation |
| `say` | Utilise la voix intégrée |
| `clone` | Utilise la voix d'un enregistrement de référence |
| `transcribe` | Rédige un brouillon de la transcription de référence avec Whisper |
| `codex-rule` | Affiche une règle Codex pour l'accès au GPU |

Les fichiers sont écrits dans `./fish-drama3-tts-output/<time>-<name>/` : `<id>-seed<seed>.wav` / `.mp3`, les originaux dans `raw/`, les réglages et durées dans `manifest.json`, et les prises avec leur texte dans `index.html`. Le post-traitement coupe les silences, ajoute un fondu de sortie de 30 ms et vise −16 LUFS à 44,1 kHz.

## Matériel

Vulkan prend en charge les cartes graphiques Intel et AMD, y compris les GPU intégrés. CUDA prend en charge NVIDIA. Metal prend en charge macOS sur Apple Silicon ou Intel ; Drama 3 y est lent, car il décode l'audio étape par étape. Voir [tailles des quantifications, mémoire requise et durées](../references/hardware.md) et [accès au GPU dans Codex](../references/troubleshooting.md#gpu_not_visible).

## Limites

- Choisir parmi plusieurs voix intégrées. Il n'y en a qu'une.
- Cloner sans transcription exacte de la référence.
- Proposer un service TTS de production en libre-service sous la [Community License](../references/license.md).

## Articles liés

- Test du modèle: [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Licence

Le skill est sous [licence MIT](../LICENSE). Respectez la [Fish Audio Community License](../references/license.md) pour le modèle et la parole générée. [Licence GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Du même auteur

Articles sur le développement de jeux et l'IA en 15 langues. <https://terryl.in/fr/blog>
