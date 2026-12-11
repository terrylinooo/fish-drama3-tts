# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Oyun diyaloglarını, anlatımları ve diğer metinleri Fish Audio Drama 3 ve [audio.cpp](https://github.com/0xShug0/audio.cpp) ile yerelde seslendiren resmî olmayan bir Claude Code ve Codex skill'i.

## Neler yapar

- Yerleşik ya da klonlanmış bir sesle, `[happy]` gibi duygu etiketleriyle çevrimdışı konuşma üretir.
- Replikleri toplu işler, yeniden kayıt için seed'leri saklar ve istenirse metni Whisper ile denetler.
- Varsayılan olarak WAV ve MP3 dışa aktarır; OGG ve tarayıcıda önizleme isteğe bağlıdır.

## Kurulum

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Ya da agent'ınıza söyleyin**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Tek bir proje için projenin içindeki `.claude/skills/fish-drama3-tts` ya da `.agents/skills/fish-drama3-tts` klasörüne clone edin. Skill görünmezse agent'ı yeniden başlatın.

Kurulum için Linux x86-64 veya macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` ve [uv](https://docs.astral.sh/uv/) gerekir. audio.cpp'yi derlemek için `cmake` ve bir C++ derleyicisi, Vulkan için ayrıca `glslc`, Metal için Xcode Command Line Tools gerekir.

## Kullanım

`doctor` ile başlayın. Kurulum gerekiyorsa onaylamadan önce planı inceleyin.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Ay üssü barına hoş geldin. Ne alırsın?
/fish-drama3-tts say [whispering] Muhafızlar uyuyor. Beni takip et, 3 versiyon
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (ya da skill'i `/skills` ile seçin)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Ay üssü barına hoş geldin. Ne alırsın?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Ya da sadece söyleyin

```
Bu repliği Drama 3 ile oku: "Ay üssü barına hoş geldin. Ne alırsın?"
me.wav'dan sesimi klonla ve "Yama yayında, hemen güncelleyin." de
lines.json'daki her repliği seslendir, her biri 3 versiyon, Godot için ogg olarak
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Donanımı, belleği, diski, araçları ve kurulu dosyaları kontrol eder |
| `setup` | Kurulumu planlar, onaydan sonra kurar |
| `say` | Yerleşik sesi kullanır |
| `clone` | Referans kayıttaki sesi kullanır |
| `transcribe` | Whisper ile referans dökümünün taslağını çıkarır |
| `codex-rule` | GPU erişimi için bir Codex kuralı yazdırır |

Çıktı `./fish-drama3-tts-output/<time>-<name>/` klasörüne gider: `<id>-seed<seed>.wav` / `.mp3`, orijinaller `raw/` içinde, ayarlar ve süreler `manifest.json` içinde, metinli kayıtlar `index.html` içinde. Son işlem sessizlikleri kırpar, 30 ms fade-out ekler ve 44,1 kHz'te −16 LUFS hedefler.

## Donanım

Vulkan, tümleşik GPU'lar dahil Intel ve AMD grafiklerini destekler. CUDA NVIDIA'yı destekler. Metal, Apple Silicon veya Intel işlemcili macOS'u destekler; Drama 3 sesi adım adım çözdüğü için Metal'de yavaştır. [Quant boyutları, bellek gereksinimleri ve süreler](../references/hardware.md) ile [Codex'te GPU erişimi](../references/troubleshooting.md#gpu_not_visible) sayfalarına bakın.

## Yapamadıkları

- Yerleşik sesler arasından seçim. Yalnızca bir tane var.
- Birebir doğru bir referans dökümü olmadan klonlama.
- [Community License](../references/license.md) kapsamında self-servis bir üretim TTS hizmeti sunma.

## İlgili yazılar

- Model testi: [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Lisans

Skill [MIT lisanslıdır](../LICENSE). Model ve üretilen konuşma için [Fish Audio Community License](../references/license.md) geçerlidir. [GGUF lisansı](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Yazarın diğer içerikleri

15 dilde oyun geliştirme ve yapay zekâ yazıları. <https://terryl.in/tr/blog>
