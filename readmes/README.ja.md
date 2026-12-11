# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Fish Audio Drama 3 と [audio.cpp](https://github.com/0xShug0/audio.cpp) で、ゲームのセリフやナレーションなどをローカルで音声化する非公式の Claude Code / Codex スキルです。

## できること

- 内蔵ボイスまたはクローンしたボイスで、オフラインで音声を生成します。`[happy]` などの感情タグに対応しています。
- セリフをまとめて処理し、録り直し用に seed を記録します。Whisper で読み上げ内容のチェックもできます。
- 標準で WAV と MP3 を書き出します。OGG とブラウザ試聴ページも出力できます。

## インストール

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**またはエージェントに頼む**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/fish-drama3-tts` か `.agents/skills/fish-drama3-tts` に clone します。スキルが見つからないときはエージェントを再起動してください。

セットアップには Linux x86-64 または macOS、Python 3.9+、`git`、`ffmpeg`、`ffprobe`、[uv](https://docs.astral.sh/uv/) が必要です。audio.cpp のビルドには `cmake` と C++ コンパイラ、Vulkan ではさらに `glslc`、Metal では Xcode Command Line Tools が必要です。

## 使い方

まず `doctor` を実行します。セットアップが必要な場合は、計画を確認してからインストールを承認してください。

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say 月面基地のバーへようこそ。何にします？
/fish-drama3-tts say [whispering] 見張りは寝ている。ついて来い、3 パターン
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** （または `/skills` でスキルを選択）
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say 月面基地のバーへようこそ。何にします？
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### 話しかけるだけでも OK

```
Drama 3 でこのセリフを読んで：「月面基地のバーへようこそ。何にします？」
me.wav から私の声をクローンして「パッチを公開した、アップデートしてね。」と言わせて
lines.json の全セリフを各 3 パターンで音声化して、Godot 用に ogg で出力して
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | ハードウェア、メモリ、ディスク、ツール、インストール済みファイルを確認 |
| `setup` | インストール計画を作り、承認後にインストール |
| `say` | 内蔵ボイスを使用 |
| `clone` | 参照録音のボイスを使用 |
| `transcribe` | Whisper で参照用書き起こしの下書きを作成 |
| `codex-rule` | Codex で GPU を使うためのルールを表示 |

出力先は `./fish-drama3-tts-output/<time>-<name>/` です。`<id>-seed<seed>.wav` / `.mp3`、元ファイルは `raw/`、設定と処理時間は `manifest.json`、各テイクとテキストは `index.html` に入ります。後処理で無音をカットし、30 ms のフェードアウトを付け、−16 LUFS・44.1 kHz にそろえます。

## ハードウェア

Vulkan は内蔵 GPU を含む Intel と AMD のグラフィックスに対応します。CUDA は NVIDIA に対応します。Metal は Apple Silicon または Intel の macOS に対応します。Drama 3 は音声を 1 ステップずつデコードするため、Metal では時間がかかります。[量子化サイズ、必要メモリ、処理時間](../references/hardware.md)と [Codex での GPU アクセス](../references/troubleshooting.md#gpu_not_visible)を参照してください。

## できないこと

- 内蔵ボイスの選択。内蔵ボイスは 1 種類だけです。
- 正確な参照用書き起こしなしでのクローン。
- [Community License](../references/license.md) のもとでのセルフサービス型の本番 TTS サービス提供。

## 関連記事

- モデル実測：[Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## ライセンス

このスキルは [MIT ライセンス](../LICENSE)です。モデルと生成した音声は [Fish Audio Community License](../references/license.md) に従ってください。[GGUF のライセンス](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE)。

## 作者のその他の記事

ゲーム開発と AI の記事を 15 言語で公開しています。<https://terryl.in/ja/blog>
