# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex yang mengisi suara dialog game, narasi, dan teks lain secara lokal dengan Fish Audio Drama 3 dan [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Fungsinya

- Membuat suara secara offline dengan suara bawaan atau suara kloning, plus tag emosi seperti `[happy]`.
- Memproses dialog sekaligus, mencatat seed untuk take ulang, dan bisa memeriksa ucapan dengan Whisper.
- Mengekspor WAV dan MP3 secara default, dengan opsi OGG dan pratinjau di browser.

## Instalasi

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Atau minta agent Anda**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/fish-drama3-tts` atau `.agents/skills/fish-drama3-tts` di dalam proyek. Mulai ulang agent jika skill tidak muncul.

Setup membutuhkan Linux x86-64 atau macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe`, dan [uv](https://docs.astral.sh/uv/). Build audio.cpp membutuhkan `cmake` dan compiler C++. Vulkan juga membutuhkan `glslc`, dan Metal membutuhkan Xcode Command Line Tools.

## Penggunaan

Mulai dengan `doctor`. Jika perlu setup, tinjau rencananya sebelum menyetujui instalasi.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Selamat datang di bar pangkalan bulan. Mau pesan apa?
/fish-drama3-tts say [whispering] Penjaganya tidur. Ikuti aku, 3 versi
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (atau pilih skill dengan `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Selamat datang di bar pangkalan bulan. Mau pesan apa?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Atau cukup bilang

```
Bacakan dialog ini dengan Drama 3: "Selamat datang di bar pangkalan bulan. Mau pesan apa?"
Kloning suaraku dari me.wav dan ucapkan "Patch sudah rilis, ayo update."
Isi suara setiap dialog di lines.json, masing-masing 3 versi, dalam ogg untuk Godot
```

| Subperintah | Fungsinya |
|---|---|
| `doctor` | Memeriksa hardware, memori, disk, tool, dan file yang terpasang |
| `setup` | Menyusun rencana instalasi, lalu memasang setelah disetujui |
| `say` | Memakai suara bawaan |
| `clone` | Memakai suara dari rekaman referensi |
| `transcribe` | Membuat draf transkrip referensi dengan Whisper |
| `codex-rule` | Menampilkan aturan Codex untuk akses GPU |

Hasilnya ada di `./fish-drama3-tts-output/<time>-<name>/`: `<id>-seed<seed>.wav` / `.mp3`, file asli di `raw/`, pengaturan dan waktu proses di `manifest.json`, serta take beserta teksnya di `index.html`. Pascaproses memangkas hening, menambahkan fade-out 30 ms, dan menargetkan −16 LUFS pada 44,1 kHz.

## Hardware

Vulkan mendukung grafis Intel dan AMD, termasuk GPU terintegrasi. CUDA mendukung NVIDIA. Metal mendukung macOS di Apple Silicon atau Intel; Drama 3 lambat di Metal karena mendekode audio selangkah demi selangkah. Lihat [ukuran kuantisasi, kebutuhan memori, dan waktu proses](../references/hardware.md) serta [akses GPU di Codex](../references/troubleshooting.md#gpu_not_visible).

## Yang tidak bisa dilakukan

- Memilih di antara suara bawaan. Hanya ada satu.
- Mengkloning tanpa transkrip referensi yang persis.
- Menyediakan layanan TTS produksi swalayan di bawah [Community License](../references/license.md).

## Artikel terkait

- Uji model: [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Lisensi

Skill ini berlisensi [MIT](../LICENSE). Ikuti [Fish Audio Community License](../references/license.md) untuk model dan suara yang dihasilkan. [Lisensi GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Lainnya dari penulis

Artikel pengembangan game dan AI dalam 15 bahasa. <https://terryl.in/id/blog>
