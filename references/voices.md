# Voices and text input

## Built-in voice

`say` often blurs the first word. In testing, "zhōumò" (weekend) sounded like "xúnwèn" (inquire), and 5 of 6 lines starting with "huānyíng" (welcome) sounded like "tèyì" (deliberately) or "hūnyīn" (marriage). Prefix a disposable word or generate more takes (`--n 3`). Cloned takes avoided this issue.

## Cloning

- Use 5–10 seconds of clean single-speaker audio without music or echo. A 6-second clip worked well.
- Use mono WAV, 16-bit or better. Convert with `ffmpeg -i in.m4a -ac 1 -ar 44100 me.wav`.
- Match the desired mood and pace. The clone carries both over.

## Emotion tags

```
[happy] We finally shipped the game!
[sad] I waited all night.
[excited] [whispering] [angry] [laughs]
[sad, tired voice] Another bug report, at three in the morning.
```

SenseVoice labeled the happy take "happy" in both modes. It labeled the sad take "sad" for the built-in voice and "neutral" for a clone with a calm reference. Fish Audio's technical report also lists `<whisper>…</whisper>`, `[pause]`, and up to 16 speaker tags (`<|speaker:0|>` through `<|speaker:15|>`).

## Several reference clips

Fish Audio reports a closer match with three references than with one. For multiple references, use `audiocpp_cli` directly and pass this option.

```
--request-option 'references=[{"text":"<|speaker:0|> transcript one","audio_path":"a.wav"},{"text":"<|speaker:0|> transcript two","audio_path":"b.wav"}]'
```

## Long text

Keep each line to 1–3 sentences under 15 seconds. Split paragraphs into separate `--jobs` entries. If words repeat across chunks, raise `text_chunk_size` (default 128 characters).

## Running audio.cpp directly

Use the skill's `--dry-run` to print the underlying commands without writing files.

```
audiocpp_cli --task tts --family fish_drama3 --backend vulkan --mode offline \
  --model drama-3-backbone-8bit-experts-Q3_K_S.gguf \
  --batch-text-file lines.txt --out-dir out --max-tokens 1500 --seed 0 --threads 6 \
  --session-option fish_drama3.context_length=2048
# cloning: --task clon, plus --voice-ref ref.wav --request-option reference_text="transcript"
```

`--batch-text-file` takes one line per row. Replace internal newlines with spaces, as the wrapper does. The CLI writes mono WAVs at `out/line_1.wav`, `line_2.wav`, and so on, with a `line_N/drama3_take.json` for each.
