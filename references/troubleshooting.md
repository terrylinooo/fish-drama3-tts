# Troubleshooting

## Vulkan build

- **CUDA/Vulkan conflict**. With `nvcc` present, a manual build needs `--backend vulkan` to avoid CUDA autodetection. `--vulkan on` alone can enable both backends. `--vulkan` accepts `on` or `off`.
- **Missing headers or glslc**. On Arch, run `sudo pacman -S --needed cmake vulkan-headers spirv-headers shaderc`. On Debian/Ubuntu, install `glslc` and the Vulkan development headers. Without sudo, setup fetches Khronos `Vulkan-Headers` (matching the loader when possible) and `SPIRV-Headers` into `$DRAMA3_HOME/sdk/vk`, then sets `VULKAN_SDK`, `CPATH`, and `PATH`. Install `glslc` separately.
- **Missing cmake**. Run `uv tool install cmake`. Check `$DRAMA3_HOME/build.log` for build errors.
- **OpenSSL**. Use `--system-openssl` only with `--native-model-manager`.

## Interrupted download

Rerun the same `setup ... --yes` command to resume the Hugging Face download.

## GPU_NOT_VISIBLE

If the GPU works in a terminal, the agent sandbox may be hiding it. Ask the user to approve the retry outside the sandbox. For a persistent Codex rule, show the user the rule printed by the script and let them decide whether to save it.

```sh
python3 scripts/fish_drama3_tts.py codex-rule
python3 ~/.agents/skills/fish-drama3-tts/scripts/fish_drama3_tts.py codex-rule
```

Use the first command from the skill checkout or the second for a user-wide Codex install. Save the rule at `~/.codex/rules/fish-drama3-tts.rules` and restart Codex.

## Output issues

- **Cut-off line**. If generation reaches its budget, split the line or raise `--max-tokens` (default 1500 frames, about 21.5 per second). `--context` (default 2048) covers the reference and text.
- **Raw WAV only**. If ffmpeg is missing, install it and regenerate.
- **Slow runs**. Close memory-heavy programs and check [RAM and backend](hardware.md).

## Whisper is missing

For `--verify` or `transcribe`, show the `setup --whisper` plan and run `setup --whisper --yes` after approval. This installs Whisper large-v3 (~3 GB).
