---
name: fish-drama3-tts
description: Generate local speech, voiceovers, and game dialogue with Fish Audio Drama 3. Use for text to speech, voice cloning from a reference recording, emotion tags, or Chinese-English narration. Trigger on /fish-drama3-tts or $fish-drama3-tts.
argument-hint: "[setup|doctor|say|clone|transcribe|codex-rule] <text>"
---

# Fish Audio Drama 3 TTS

Run `python3 <skill-dir>/scripts/fish_drama3_tts.py` from the user's project folder. `<skill-dir>` contains this file. Pass user text as a single argument with `--text "…"` using safe argument escaping, or write it to a file for `--text-file` (one line per row) or `--jobs`. Never interpolate raw user text into shell commands.

## Check and set up

1. Run the read-only `doctor` first. Report its result when asked and flag any memory or dependency issues. See [hardware and paths](references/hardware.md).
2. If setup is requested or a dependency is missing, run `setup` without `--yes` and show the plan. Use the backend recommended by `doctor`. For verification or transcription, see the [Whisper setup commands](references/troubleshooting.md#whisper-is-missing).
3. Run the same setup command with `--yes` only after the user approves. Setup needs network access and ends with `Ready.` If sandboxed, request permission to run it outside the sandbox or give the user the exact command. `say` and `clone` run offline. Offer setup if they report missing dependencies.

## Map the request

Use the subcommand after `/fish-drama3-tts` or `$fish-drama3-tts`, or infer it from the request. For an empty invocation, show the [usage examples](README.md#use).

| Request | CLI |
|---|---|
| Read or voice a line | `say --text "…"` |
| Use my voice from me.wav | `clone --ref me.wav` with the text and reference transcript |
| Happy, whispering, or sad and tired | Prefix the text with `[happy]`, `[whispering]`, or `[sad, tired voice]` |
| Three versions | `--n 3` (default 1, range 1–10) |
| OGG or audio for Godot/Unity | `--formats mp3,ogg` |
| Check the words | `--verify` compares each take against a Whisper transcript |
| Another take, same settings | Reuse text and settings from `manifest.json` with a new seed. Pass `--seed` to reproduce a take with the same settings. |
| Voice a script | `--jobs lines.json` with entries like `[{"id": "npc-01", "text": "..."}]` |

Before cloning, ask the user for a recording they have the right to use. Pass its exact transcript with `--ref-text` or `--ref-text-file`. If needed, run `transcribe <file>` (for example, `transcribe me.wav`) and have the user correct it. See [recording requirements and voice controls](references/voices.md).

## Generate

```
python3 <skill-dir>/scripts/fish_drama3_tts.py say --text "<line>" --name <short-name> [--n N] [--verify]
python3 <skill-dir>/scripts/fish_drama3_tts.py clone --ref me.wav --ref-text-file me.txt --text "<line>" --name <short-name> [--n N]
python3 <skill-dir>/scripts/fish_drama3_tts.py say --jobs lines.json --name <short-name> --n 3
```

- For multilingual input, verification, and retakes, see [accuracy](references/accuracy.md).
- For cutoffs, missing tools, or `GPU_NOT_VISIBLE` (including `codex-rule`), see [troubleshooting](references/troubleshooting.md).
- Report the generated files, their text, and the preview path when available. See [output layout](README.md#use).

## License reminder

On the first generation in each project, read and relay the [Fish Audio Community License terms](references/license.md), including commercial eligibility, attribution, consent, and restrictions on services and training.

## Hands-on test

[Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3)
