# fish-drama3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex يحوّل حوارات الألعاب والسرد وأي نص آخر إلى صوت محليًا باستخدام Fish Audio Drama 3 و[audio.cpp](https://github.com/0xShug0/audio.cpp).

## ما الذي يفعله

- يولّد الكلام دون اتصال بالصوت المدمج أو بصوت مستنسخ، مع وسوم مشاعر مثل `[happy]`.
- يعالج الجمل دفعةً واحدة، ويحفظ قيم seed لإعادة التسجيل، ويمكنه التحقق من النص باستخدام Whisper.
- يصدّر WAV وMP3 افتراضيًا، مع OGG وصفحة معاينة في المتصفح اختياريًا.

## التثبيت

**Claude Code**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.claude/skills/fish-drama3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/fish-drama3-tts ~/.agents/skills/fish-drama3-tts
```

**أو اطلب ذلك من الـ agent**
```
Install this skill: https://github.com/terrylinooo/fish-drama3-tts
```

لاستخدامه في مشروع واحد، انسخه بـ clone إلى `.claude/skills/fish-drama3-tts` أو `.agents/skills/fish-drama3-tts` داخل المشروع. أعد تشغيل الـ agent إذا لم يظهر الـ skill.

يتطلب الإعداد Linux x86-64 أو macOS وPython 3.9+ و`git` و`ffmpeg` و`ffprobe` و[uv](https://docs.astral.sh/uv/). يحتاج بناء audio.cpp إلى `cmake` ومترجم C++، ويحتاج Vulkan أيضًا إلى `glslc`، ويحتاج Metal إلى Xcode Command Line Tools.

## الاستخدام

ابدأ بـ `doctor`. إذا لزم الإعداد، راجع الخطة قبل الموافقة على التثبيت.

**Claude Code**
```
/fish-drama3-tts doctor
/fish-drama3-tts setup
/fish-drama3-tts say أهلًا بك في حانة قاعدة القمر. ماذا أقدّم لك؟
/fish-drama3-tts say [whispering] الحراس نائمون. اتبعني، 3 نسخ
/fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
/fish-drama3-tts transcribe me.wav
```

**Codex** (أو اختر الـ skill عبر `/skills`)
```
$fish-drama3-tts doctor
$fish-drama3-tts setup
$fish-drama3-tts say أهلًا بك في حانة قاعدة القمر. ماذا أقدّم لك؟
$fish-drama3-tts clone me.wav [happy] Our game is finally out, come and play!
```

### أو قلها ببساطة

```
اقرأ هذه الجملة بـ Drama 3: "أهلًا بك في حانة قاعدة القمر. ماذا أقدّم لك؟"
استنسخ صوتي من me.wav وقل "التحديث متاح الآن، حدّثوا اللعبة."
أنشئ صوتًا لكل جملة في lines.json، 3 نسخ لكل منها، بصيغة ogg لـ Godot
```

| الأمر الفرعي | الوظيفة |
|---|---|
| `doctor` | يفحص العتاد والذاكرة والقرص والأدوات والملفات المثبّتة |
| `setup` | يضع خطة التثبيت ثم يثبّت بعد الموافقة |
| `say` | يستخدم الصوت المدمج |
| `clone` | يستخدم صوتًا من تسجيل مرجعي |
| `transcribe` | يكتب مسودة النص المرجعي باستخدام Whisper |
| `codex-rule` | يطبع قاعدة Codex للوصول إلى GPU |

تُحفظ المخرجات في `./fish-drama3-tts-output/<time>-<name>/`: الملفات `<id>-seed<seed>.wav` / `.mp3`، والأصلية في `raw/`، والإعدادات والأزمنة في `manifest.json`، والتسجيلات مع نصوصها في `index.html`. تقصّ المعالجة اللاحقة الصمت، وتضيف تلاشيًا بطول 30 ms، وتضبط الصوت على −16 LUFS بتردد 44.1 kHz.

## العتاد

يدعم Vulkan رسوميات Intel وAMD بما فيها وحدات GPU المدمجة. ويدعم CUDA بطاقات NVIDIA. ويدعم Metal أجهزة macOS بمعالجات Apple Silicon أو Intel، لكن Drama 3 بطيء على Metal لأنه يفك ترميز الصوت خطوة واحدة في كل مرة. راجع [أحجام التكميم ومتطلبات الذاكرة والأزمنة](../references/hardware.md) و[الوصول إلى GPU في Codex](../references/troubleshooting.md#gpu_not_visible).

## ما لا يستطيع فعله

- الاختيار بين أصوات مدمجة. يوجد صوت واحد فقط.
- الاستنساخ دون نص مرجعي مطابق تمامًا.
- تقديم خدمة TTS إنتاجية بالخدمة الذاتية بموجب [Community License](../references/license.md).

## مقالات ذات صلة

- تجربة النموذج: [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) ⭐ | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## الترخيص

الـ skill مرخّص بـ [MIT](../LICENSE). التزم بـ [Fish Audio Community License](../references/license.md) للنموذج والكلام المولَّد. [ترخيص GGUF](https://huggingface.co/Jmica/Drama-3-GGUF/blob/main/LICENSE).

## المزيد من المؤلف

مقالات عن تطوير الألعاب والذكاء الاصطناعي بـ 15 لغة. <https://terryl.in/ar/blog>
