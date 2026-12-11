# Hardware and backends

The official 35B mixture-of-experts model uses about 3B parameters per token. Its ~81 GB weights need an NVIDIA GPU with 48 GB or more. This skill uses [Jmica's GGUF quants](https://huggingface.co/Jmica/Drama-3-GGUF) with [audio.cpp](https://github.com/0xShug0/audio.cpp).

| Quant | File size |
|---|---|
| Q2_K (CPU setup default) | 15.9 GiB |
| Q3_K_S (GPU setup default) | 18.9 GiB |
| Q4_K_S | 22.9 GiB |

The setup default `--backend auto` follows `doctor`: `cuda` for NVIDIA, `vulkan` for Intel or AMD, `metal` on macOS, and `cpu` as a slow fallback. Setup uses audio.cpp's Linux or Metal build script.

Integrated GPUs share system memory. Q3_K_S needs about 19 GB free during generation, so 16 GB is too little for comfortable use even with Q2_K. Blender or Godot running alongside generation can slow it severalfold.

## macOS

Apple Silicon or Intel Macs run audio.cpp with the Metal backend (`--backend metal`, chosen by `doctor`). Install the build tools:

```bash
xcode-select --install
brew install cmake ffmpeg
```

Setup builds `audiocpp_cli` with `scripts/build_metal.sh --deployment-build --model-set custom --models fish_drama3 --target audiocpp_cli` into `build/macos-metal-release`. A Homebrew install of audio.cpp is reused when present:

```bash
brew tap 0xShug0/audio-cpp
brew trust 0xShug0/audio-cpp
brew install audio-cpp
```

Drama 3 is slow on Metal because its decoder runs one audio step at a time. Mac unified memory follows the same rule as integrated GPUs: Q3_K_S needs about 19 GB free.

## Measured speed

Vulkan, Q3_K_S, Intel Core Ultra 5 322 integrated graphics, 62 GB RAM.

| Operation | Time |
|---|---|
| Built-in voice | ~22 s per line |
| Clone | ~30 s per line (26–39 s for a 5-second line) |
| Model load | 10–20 s, once per seed for the batch |

## Paths and overrides

- Runtime, SDK, and models: `~/.local/share/fish-drama3-tts`. Set `DRAMA3_HOME` to override. The legacy v0.1 directory `~/tts/fish-drama3-tts` takes precedence over the default if present.
- Reuse a build with the `fish_drama3` family via `AUDIOCPP_HOME` (checkout) or `AUDIOCPP_CLI` (binary).
- For generation, `DRAMA3_MODEL` sets the GGUF file. `DRAMA3_BACKEND` selects `vulkan`, `cuda`, `metal`, or `cpu` and must match the build.
- Whisper cache: `~/.cache/huggingface` (override with `HF_HOME`).
