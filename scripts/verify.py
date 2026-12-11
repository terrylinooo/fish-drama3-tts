"""Whisper check, run by the skill CLI inside a temporary uv environment (faster-whisper, OpenCC, pypinyin).

stdin : {"mode": "check" | "transcribe", "model": "large-v3", "aliases": "<tsv or null>",
         "items": [{"file": "/abs/a.wav", "text": "the line", "lang": "zh" | null}, ...]}
stdout: one JSON object per item: {"file", "heard", "ok", "error_rate"}

Comparison rules
- Chinese is converted to Simplified, then to toneless pinyin, so homophones Whisper picks (的/得) do not count.
- Arabic numerals become Chinese numerals for Chinese lines (10 点 = 十点); punctuation, spaces and case are ignored.
- Tags that are not spoken ([happy], <laughter>, CMU phonemes like [K][L][AO1][D]) are removed from the line.
- Aliases TSV: word<TAB>(optional second column)<TAB>spellings Whisper may use, comma separated. Claude is often
  written as "cloud"; listing it counts that as correct.
Whisper catches wrong words only; it cannot hear a wrong tone on a polyphonic character, accent or prosody.
"""
import json
import os
import re
import sys

try:
    from opencc import OpenCC
    t2s = OpenCC("t2s").convert
except Exception:
    def t2s(s):
        return s
try:
    from pypinyin import lazy_pinyin, Style
except Exception:
    lazy_pinyin = None

DIG = "零一二三四五六七八九"


def zh_num(n):
    """0..99999999 as spoken Chinese (10 -> 十, 120 -> 一百二十)."""
    if n < 10:
        return DIG[n]
    if n >= 10**4:
        hi, lo = divmod(n, 10**4)
        return zh_num(hi) + "万" + ("零" if 0 < lo < 1000 else "") + (zh_num(lo) if lo else "")
    s, out, zero = str(n), "", False
    for i, ch in enumerate(s):
        d, unit = int(ch), ["千", "百", "十", ""][4 - len(s) + i]
        if d == 0:
            zero = True
        else:
            out += ("零" if zero and out else "") + DIG[d] + unit
            zero = False
    return out[1:] if out.startswith("一十") else out


def load_aliases(path):
    pairs = []
    if path and os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            if line.strip() and not line.startswith("#"):
                f = line.rstrip("\n").split("\t")
                col = f[2] if len(f) > 2 else (f[1] if len(f) == 2 and not f[1].startswith("[") else "")
                for a in col.split(","):
                    if a.strip():
                        pairs.append((t2s(a.strip()).lower(), t2s(f[0].strip()).lower()))
    return pairs


def tokens(s, aliases, zh):
    s = t2s(s).lower()
    for a, w in aliases:
        s = re.sub(rf"(?<![a-z0-9]){re.escape(a)}(?![a-z0-9])", w, s)
    if zh:
        s = re.sub(r"\d+", lambda m: zh_num(int(m.group())) if len(m.group()) <= 8 else m.group(), s)
    out = []
    for m in re.finditer(r"[一-鿿]+|[^\W_]", s):
        g = m.group()
        if re.match(r"[一-鿿]", g):
            out += lazy_pinyin(g, style=Style.NORMAL) if lazy_pinyin else list(g)
        else:
            out.append(g)
    return out


def cer(ref, hyp):
    d = list(range(len(hyp) + 1))
    for i, r in enumerate(ref, 1):
        p, d[0] = d[0], i
        for j, h in enumerate(hyp, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r != h))
    return d[-1] / max(len(ref), 1)


def strip_tags(text):
    text = re.sub(r"<\|[^|]*\|>|</?[a-z_]+>", "", text)
    return re.sub(r"\[[^\]]*\]", "", text)


def main():
    req = json.load(sys.stdin)
    from faster_whisper import WhisperModel
    m = WhisperModel(req.get("model", "large-v3"), device="cpu", compute_type="int8")
    aliases = load_aliases(req.get("aliases"))
    for it in req["items"]:
        lang = it.get("lang")
        lang = {"yue": "zh", "zh-tw": "zh", "zh-cn": "zh"}.get(lang, lang)
        segs, info = m.transcribe(it["file"], language=lang, beam_size=5)
        heard = "".join(s.text for s in segs).strip()
        res = {"file": it["file"], "heard": heard, "lang": lang or info.language}
        if req.get("mode") == "check":
            zh = (lang or info.language) == "zh"
            c = cer(tokens(strip_tags(it["text"]), aliases, zh), tokens(heard, aliases, zh))
            res.update(ok=c == 0, error_rate=round(c, 3))
        print(json.dumps(res, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
