# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Skill không chính thức cho Claude Code và Codex, lồng tiếng cục bộ cho thoại game, lời dẫn và các văn bản khác bằng Fish Audio Drama 3 và [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Tính năng

- Tạo giọng nói offline bằng giọng có sẵn hoặc giọng nhân bản, hỗ trợ thẻ cảm xúc như `[happy]`.
- Xử lý câu thoại theo lô, lưu seed để thu lại, và có thể kiểm tra lời đọc bằng Whisper.
- Mặc định xuất WAV và MP3, tùy chọn thêm OGG và trang nghe thử trên trình duyệt.

## Cài đặt

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**Hoặc nhờ agent của bạn**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

Nếu chỉ dùng cho một dự án, hãy clone vào `.claude/skills/fish-drama3-tts` hoặc `.agents/skills/fish-drama3-tts` bên trong dự án. Khởi động lại agent nếu không thấy skill.

Cài đặt cần Linux x86-64 hoặc macOS, Python 3.9+, `git`, `ffmpeg`, `ffprobe` và [uv](https://docs.astral.sh/uv/). Build audio.cpp cần `cmake` và trình biên dịch C++. Vulkan cần thêm `glslc`, Metal cần Xcode Command Line Tools.

## Cách dùng

Bắt đầu với `doctor`. Nếu cần cài đặt, hãy xem kế hoạch trước khi đồng ý.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say Chào mừng đến quán bar của căn cứ mặt trăng. Bạn muốn dùng gì?
/fish-drama3-tts say [whispering] Lính gác ngủ rồi. Đi theo tôi, 3 phiên bản
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (hoặc chọn skill bằng `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say Chào mừng đến quán bar của căn cứ mặt trăng. Bạn muốn dùng gì?
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### Hoặc chỉ cần nói

```
Đọc câu này bằng Drama 3: "Chào mừng đến quán bar của căn cứ mặt trăng. Bạn muốn dùng gì?"
Nhân bản giọng tôi từ me.wav và nói "Bản vá đã lên, cập nhật đi nhé."
Lồng tiếng mọi câu trong lines.json, mỗi câu 3 phiên bản, xuất ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra phần cứng, bộ nhớ, ổ đĩa, công cụ và tệp đã cài |
| `setup` | Lập kế hoạch cài đặt, cài sau khi được đồng ý |
| `say` | Dùng giọng có sẵn |
| `clone` | Dùng giọng từ bản ghi tham chiếu |
| `transcribe` | Soạn bản nháp lời thoại tham chiếu bằng Whisper |
| `codex-rule` | In quy tắc Codex để truy cập GPU |

Kết quả nằm trong `./fish-drama3-tts-output/<time>-<name>/`: `<id>-seed<seed>.wav` / `.mp3`, tệp gốc trong `raw/`, thiết lập và thời gian trong `manifest.json`, các bản thu kèm văn bản trong `index.html`. Hậu kỳ cắt khoảng lặng, thêm fade-out 30 ms và chuẩn hóa về −16 LUFS ở 44,1 kHz.

## Phần cứng

Vulkan hỗ trợ đồ họa Intel và AMD, kể cả GPU tích hợp. CUDA hỗ trợ NVIDIA. Metal hỗ trợ macOS trên Apple Silicon hoặc Intel; Drama 3 chạy chậm trên Metal vì giải mã âm thanh từng bước một. Xem [kích thước bản lượng tử hóa, yêu cầu bộ nhớ và thời gian](../references/hardware.md) và [truy cập GPU trong Codex](../references/troubleshooting.md#gpu_not_visible).

## Những gì không làm được

- Chọn giữa nhiều giọng có sẵn. Chỉ có một giọng.
- Nhân bản khi không có lời thoại tham chiếu chính xác.
- Cung cấp dịch vụ TTS production dạng tự phục vụ theo [Community License](../references/license.md).

## Bài viết liên quan

- Thử nghiệm mô hình: [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Giấy phép

Skill dùng [giấy phép MIT](../LICENSE). Mô hình và giọng nói tạo ra tuân theo [Fish Audio Community License](../references/license.md). [Giấy phép GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## Thêm từ tác giả

Bài viết về phát triển game và AI bằng 15 ngôn ngữ. <https://terryl.in/vi/blog>
