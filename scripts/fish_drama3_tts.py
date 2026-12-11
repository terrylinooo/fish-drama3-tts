#!/usr/bin/env python3
"""fish-drama3-tts CLI: read lines with Fish Audio Drama 3 on your own computer (audio.cpp, GGUF).

Subcommands
  doctor        Read-only check: hardware, memory, disk, tools, what is installed.
  setup         Show an install plan; with --yes, build audio.cpp and download the GGUF model.
  say           Read text with the model's built-in voice.
  clone         Read text in the voice of a reference recording (needs its exact transcript).
  transcribe    Write down what a reference recording says (Whisper), to check the transcript.
  codex-rule    Print a Codex rule so the GPU works inside Codex.

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
The model itself runs inside audio.cpp's `audiocpp_cli` binary.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import html
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SKILL = "fish-drama3-tts"
SKILL_VERSION = "0.2.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
OUT_DEFAULT = f"{SKILL}-output"


def _home() -> Path:
    env = os.environ.get("DRAMA3_HOME")
    if env:
        return Path(env).expanduser()
    legacy = Path.home() / "tts" / SKILL  # location used by v0.1
    return legacy if legacy.exists() else Path.home() / ".local/share" / SKILL


HOME = _home()
AUDIOCPP_URL = "https://github.com/0xShug0/audio.cpp"
GGUF_REPO = "Jmica/Drama-3-GGUF"
QUANTS = {"Q2_K": 15.9, "Q3_K_S": 18.9, "Q4_K_S": 22.9}  # GiB
DEFAULT_QUANT = "Q3_K_S"
SAMPLE_RATE = 44100
TOKENS_PER_SEC = 21.5
WHISPER_MODEL = "large-v3"
WHISPER_REPO = "Systran/faster-whisper-large-v3"
WHISPER_PKGS = ["faster-whisper", "av<16", "opencc-python-reimplemented", "pypinyin"]
TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse")


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "line"


def gguf_name(q: str) -> str:
    return f"drama-3-backbone-8bit-experts-{q}.gguf"


def model_dir() -> Path:
    return HOME / "models" / "Drama-3-GGUF"


def find_model(explicit: str | None = None) -> Path | None:
    p = explicit or os.environ.get("DRAMA3_MODEL")
    if p:
        return Path(p).expanduser()
    for q in [DEFAULT_QUANT, *QUANTS]:
        f = model_dir() / gguf_name(q)
        if f.exists():
            return f
    return None


def is_mac() -> bool:
    return platform.system() == "Darwin"


def default_backend() -> str:
    return "metal" if is_mac() else "vulkan"


def brew_cli() -> Path | None:
    """audiocpp_cli installed by Homebrew (brew install audio-cpp, a full Metal build)."""
    w = shutil.which("audiocpp_cli") if is_mac() else None
    return Path(w) if w else None


def cli_candidates() -> list[Path]:
    if os.environ.get("AUDIOCPP_CLI"):
        return [Path(os.environ["AUDIOCPP_CLI"]).expanduser()]
    roots = [Path(os.environ["AUDIOCPP_HOME"]).expanduser()] if os.environ.get("AUDIOCPP_HOME") else []
    roots.append(HOME / "audio.cpp")
    found = []
    for r in roots:
        found += [Path(p) for p in sorted(glob.glob(str(r / "build" / "*" / "bin" / "audiocpp_cli")))]
    if brew_cli():
        found.append(brew_cli())
    return found


def find_cli(backend: str | None) -> Path | None:
    c = cli_candidates()
    if backend:
        for p in c:
            if f"-{backend}-" in str(p) or (backend == "metal" and p == brew_cli()):
                return p
    return c[0] if c else None


def backend_of(cli: Path | None) -> str | None:
    if cli and cli == brew_cli():
        return "metal"
    m = re.search(r"(?:linux|macos)-([a-z]+)-", str(cli or ""))
    return m.group(1) if m else None


def hf_cache() -> Path:
    return Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).expanduser()


def whisper_ready() -> bool:
    return (hf_cache() / "hub" / ("models--" + WHISPER_REPO.replace("/", "--"))).exists()


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        r = run(["sysctl", "-n", "hw.memsize"], capture_output=True) if shutil.which("sysctl") else None
        info["ram_gb"] = round(int(r.stdout) / 1e9, 1) if r and r.returncode == 0 and r.stdout.strip().isdigit() else None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    build_tools = ("cmake", "c++", "xcrun") if info["os"] == "Darwin" else ("cmake", "c++", "glslc")
    info["tools"] = {t: bool(shutil.which(t)) for t in ("git", "uv", "ffmpeg", "ffprobe", *build_tools)}
    gpus = []
    if shutil.which("nvidia-smi") and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0:
        gpus.append("nvidia")
    if info["os"] == "Linux":
        vendors = {"0x8086": "intel", "0x1002": "amd"}
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            g = vendors.get(v.read_text().strip())
            if g and g not in gpus:
                gpus.append(g)
    if info["os"] == "Darwin":
        gpus.append("metal")
    info["gpus"] = gpus
    if info["os"] == "Darwin":
        info["recommended"] = "metal"
        info["why"] = ("macOS: the metal backend runs Drama 3 on the Mac's GPU. Drama 3 decodes one step at a time, "
                       "so each line takes a long time on Metal.")
        if not (brew_cli() or find_cli("metal") or (info["tools"]["xcrun"] and info["tools"]["cmake"])):
            info["why"] += (" To build it, install the Xcode Command Line Tools (xcode-select --install) and CMake "
                            "(brew install cmake), or install audio.cpp with Homebrew.")
    elif info["os"] != "Linux":
        info["recommended"] = "none"
        info["why"] = ("This skill builds audio.cpp on Linux or macOS. On Windows, install WSL2 (Ubuntu) and run "
                       "Claude Code or Codex inside Ubuntu.")
    elif "nvidia" in gpus:
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU found: the cuda backend is the fastest."
    elif "intel" in gpus or "amd" in gpus:
        info["recommended"] = "vulkan"
        info["why"] = ("Intel/AMD graphics found: the vulkan backend runs Drama 3 on it. Integrated graphics share "
                       "system memory, so the model fits when the machine has enough RAM.")
    else:
        info["recommended"] = "cpu"
        info["why"] = "No GPU found: the cpu backend works but is very slow; use the Q2_K quant."
    ram = info["ram_gb"] or 0
    info["memory_note"] = (f"{ram} GB RAM: Q3_K_S needs about 19 GB free while generating; Q2_K is 15.9 GiB. "
                           "Below 24 GB the model does not fit comfortably." if ram < 24 else
                           f"{ram} GB RAM: enough for Q3_K_S (about 19 GB while generating).")
    return info


def installed() -> dict:
    cli = find_cli(None)
    models = {q: (model_dir() / gguf_name(q)).exists() for q in QUANTS}
    return {"home": str(HOME), "audiocpp_cli": str(cli) if cli else None, "backend": backend_of(cli),
            "all_cli": [str(c) for c in cli_candidates()], "models": models,
            "model_env": os.environ.get("DRAMA3_MODEL"), "whisper": whisper_ready()}


def cmd_doctor(a) -> int:
    info, inst = detect(), installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Home       {HOME}")
    say(f"audio.cpp  {inst['audiocpp_cli'] or 'not built'}" + (f" ({inst['backend']})" if inst["backend"] else ""))
    have = [q for q, ok in inst["models"].items() if ok]
    m = find_model()
    say(f"Model      {m if m and m.exists() else 'not downloaded'}" + (f"  (quants here: {', '.join(have)})" if have else ""))
    say(f"Whisper    {'ready (--verify, transcribe)' if inst['whisper'] else 'not downloaded (only needed for --verify and transcribe)'}")
    say(f"Memory     {info['memory_note']}")
    say(f"Suggested  {info['recommended']}: {info['why']}")
    if not (inst["audiocpp_cli"] and m and m.exists()):
        say("Next       run setup (it shows the plan first and changes nothing without --yes).")
    return 0


# ---------------------------------------------------------------- setup
def plan(backend: str, quant: str, whisper: bool) -> dict:
    cli = find_cli(backend)
    model = model_dir() / gguf_name(quant)
    p = {"backend": backend, "quant": quant, "home": str(HOME), "steps": [], "downloads": [], "notes": []}
    if cli:
        p["steps"].append(f"reuse audiocpp_cli at {cli} (it must be built with the fish_drama3 model family)")
    elif backend == "metal":
        p["steps"].append(f"git clone --recursive {AUDIOCPP_URL} -> {HOME / 'audio.cpp'}")
        p["steps"].append("build only Drama 3 and the CLI: scripts/build_metal.sh --deployment-build "
                          "--model-set custom --models fish_drama3 --target audiocpp_cli")
    else:
        p["steps"].append(f"git clone --recursive {AUDIOCPP_URL} -> {HOME / 'audio.cpp'}")
        p["steps"].append(f"build only Drama 3 and the CLI: scripts/build_linux.sh --backend {backend} "
                          "--model-set custom --models fish_drama3 --target audiocpp_cli")
        if backend == "vulkan" and not (Path("/usr/include/vulkan/vulkan.h").exists() and Path("/usr/include/spirv").exists()):
            p["steps"].append(f"no system Vulkan/SPIR-V headers: fetch Khronos Vulkan-Headers and SPIRV-Headers into {HOME / 'sdk/vk'} (no sudo)")
    if model.exists():
        p["steps"].append(f"reuse model {model}")
    else:
        p["downloads"].append({"what": f"{GGUF_REPO} {gguf_name(quant)}", "size": f"{QUANTS[quant]} GiB",
                               "to": str(model_dir())})
    if whisper and not whisper_ready():
        p["downloads"].append({"what": f"Whisper {WHISPER_MODEL} ({WHISPER_REPO}) for --verify and transcribe",
                               "size": "~3 GB", "to": str(hf_cache())})
    if backend == "vulkan":
        p["notes"].append("Vulkan builds need glslc (Arch: shaderc; Debian/Ubuntu: glslc) and the Vulkan loader.")
    if backend == "cpu":
        p["notes"].append("The cpu backend is very slow. Q2_K is the lightest quant.")
    if backend == "metal":
        p["notes"].append("Metal builds need the Xcode Command Line Tools (xcode-select --install) and CMake "
                          "(brew install cmake). Homebrew alternative: brew tap 0xShug0/audio-cpp && "
                          "brew trust 0xShug0/audio-cpp && brew install audio-cpp")
        p["notes"].append("Drama 3 is slow on Metal: it decodes one audio step at a time. Expect long waits per line.")
    p["notes"].append("The official weights (about 81 GB) need a 48 GB+ NVIDIA GPU; this skill uses the community GGUF quants.")
    p["notes"].append("Large downloads that stall can be resumed by running setup --yes again.")
    p["writes"] = [str(HOME)] + ([str(hf_cache())] if whisper else [])
    return p


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}  quant={p['quant']}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:" if p["downloads"] else "Downloads: none")
    for d in p["downloads"]:
        say(f"  - {d['what']} ({d['size']}) -> {d['to']}")
    for n in p["notes"]:
        say(f"Note: {n}")


def vulkan_env() -> dict:
    """Use system Vulkan headers when present; otherwise fetch the Khronos headers into HOME/sdk/vk (no sudo)."""
    if Path("/usr/include/vulkan/vulkan.h").exists() and Path("/usr/include/spirv").exists():
        return {}
    sdk = HOME / "sdk"
    vk = sdk / "vk"
    if not (vk / "include/vulkan/vulkan.h").exists():
        sdk.mkdir(parents=True, exist_ok=True)
        loader = ""
        if shutil.which("vulkaninfo"):
            r = run(["vulkaninfo", "--summary"], capture_output=True)
            m = re.search(r"Vulkan Instance Version:\s*([\d.]+)", r.stdout or "")
            loader = m.group(1) if m else ""
        if not (sdk / "Vulkan-Headers").exists():
            cmd = ["git", "clone", "-q", "--depth", "1"]
            r = run(cmd + (["--branch", f"v{loader}"] if loader else []) +
                    ["https://github.com/KhronosGroup/Vulkan-Headers.git"], cwd=sdk)
            if r.returncode != 0:
                run(cmd + ["https://github.com/KhronosGroup/Vulkan-Headers.git"], cwd=sdk, check=True)
        if not (sdk / "SPIRV-Headers").exists():
            run(["git", "clone", "-q", "--depth", "1", "https://github.com/KhronosGroup/SPIRV-Headers.git"], cwd=sdk, check=True)
        for d in ("include", "lib", "bin"):
            (vk / d).mkdir(parents=True, exist_ok=True)
        for src in (sdk / "Vulkan-Headers/include", sdk / "SPIRV-Headers/include"):
            shutil.copytree(src, vk / "include", dirs_exist_ok=True)
        for lib in ("/usr/lib/libvulkan.so", "/usr/lib/x86_64-linux-gnu/libvulkan.so"):
            if Path(lib).exists() and not (vk / "lib/libvulkan.so").exists():
                os.symlink(lib, vk / "lib/libvulkan.so")
        if shutil.which("glslc") and not (vk / "bin/glslc").exists():
            os.symlink(shutil.which("glslc"), vk / "bin/glslc")
    return {"VULKAN_SDK": str(vk), "PATH": f"{vk / 'bin'}:{os.environ.get('PATH', '')}", "CPATH": str(vk / "include")}


def build_audiocpp(backend: str, jobs: int) -> Path:
    src = HOME / "audio.cpp"
    if not (src / ".git").exists():
        run(["git", "clone", "--recursive", AUDIOCPP_URL + ".git", str(src)], check=True)
    run(["git", "-C", str(src), "submodule", "update", "--init", "--recursive"], check=True)
    env = dict(os.environ)
    if backend == "vulkan":
        env.update(vulkan_env())
        if not shutil.which("glslc", path=env["PATH"]):
            raise SystemExit("glslc is missing (Arch: shaderc; Debian/Ubuntu: glslc)")
    # Always pass --backend: on machines with nvcc the default CUDA auto-detection clashes with Vulkan.
    # Do not add --system-openssl (it belongs with --native-model-manager).
    log = HOME / "build.log"
    script = (["./scripts/build_metal.sh", "--deployment-build"] if backend == "metal"
              else ["./scripts/build_linux.sh", "--backend", backend])
    with open(log, "w") as fh:
        r = subprocess.run([*script, "--model-set", "custom", "--models", "fish_drama3",
                            "--target", "audiocpp_cli", "--jobs", str(jobs)],
                           cwd=src, env=env, stdout=fh, stderr=subprocess.STDOUT)
    cli = find_cli(backend)
    if r.returncode != 0 or not cli:
        raise SystemExit(f"audio.cpp build failed; see {log}")
    return cli


def cmd_setup(a) -> int:
    info = detect()
    backend = info["recommended"] if a.backend == "auto" else a.backend
    if backend == "none":
        raise SystemExit(info["why"])
    if (info["os"] == "Darwin") != (backend == "metal"):
        raise SystemExit("Use --backend metal on macOS; metal is for macOS only.")
    quant = a.quant or ("Q2_K" if backend == "cpu" else DEFAULT_QUANT)
    p = plan(backend, quant, a.whisper)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    need = ["git", "uv", "ffmpeg", "ffprobe"] + ([] if find_cli(backend) else
                                                ["cmake", "c++"] + (["xcrun"] if backend == "metal" else []))
    miss = [t for t in need if not shutil.which(t)]
    if miss:
        raise SystemExit(f"missing tools: {', '.join(miss)}")
    HOME.mkdir(parents=True, exist_ok=True)
    cli = find_cli(backend) or build_audiocpp(backend, a.jobs)
    say(f"audiocpp_cli: {cli}")
    model = model_dir() / gguf_name(quant)
    if not model.exists():
        model_dir().mkdir(parents=True, exist_ok=True)
        say(f"Downloading {gguf_name(quant)} (~{QUANTS[quant]} GiB) ...")
        r = run(["uv", "run", "--no-project", "--python", "3.12", "--with", "huggingface_hub",
                 "hf", "download", GGUF_REPO, gguf_name(quant), "--local-dir", str(model_dir())])
        if r.returncode != 0 or not model.exists():
            raise SystemExit("download stopped; run the same setup command again to resume")
    if a.whisper and not whisper_ready():
        prefetch_whisper()
    say(f"\nReady. backend={backend}, model={model}")
    return 0


# ---------------------------------------------------------------- whisper (verify / transcribe)
def prefetch_whisper() -> None:
    say(f"Downloading Whisper {WHISPER_MODEL} ...")
    cmd = ["uv", "run", "--no-project", "--python", "3.12"] + sum([["--with", p] for p in WHISPER_PKGS], []) + \
          ["python", "-c", f"from faster_whisper import WhisperModel; WhisperModel('{WHISPER_MODEL}', device='cpu', compute_type='int8')"]
    if run(cmd).returncode != 0:
        raise SystemExit("Whisper download failed")


def whisper(items: list[dict], mode: str, aliases: str | None = None) -> list[dict]:
    """Run scripts/verify.py in a temporary uv environment, offline. items: [{file, text, lang}]."""
    if not whisper_ready():
        raise SystemExit("Whisper is not downloaded. Run: setup --whisper (plan), then setup --whisper --yes")
    cmd = ["uv", "run", "--offline", "--no-project", "--python", "3.12"] + sum([["--with", p] for p in WHISPER_PKGS], []) + \
          ["python", "-I", str(SKILL_DIR / "scripts" / "verify.py")]
    payload = {"mode": mode, "model": WHISPER_MODEL, "aliases": aliases, "items": items}
    r = run(cmd, input=json.dumps(payload), capture_output=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
    out = []
    for line in r.stdout.splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    if r.returncode != 0 and not out:
        raise SystemExit("Whisper failed:\n" + r.stderr[-1500:])
    return out


def cmd_transcribe(a) -> int:
    res = whisper([{"file": str(Path(a.ref).resolve()), "text": "", "lang": a.lang}], "transcribe")
    for r in res:
        say(r.get("heard", ""))
    say("\nCheck this against the recording word for word before using it as --ref-text.")
    return 0


# ---------------------------------------------------------------- generate
def load_jobs(a) -> list[dict]:
    if a.jobs:
        jobs = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        for i, j in enumerate(jobs, 1):
            j.setdefault("id", f"line-{i:02d}")
        return jobs
    if a.text_file:
        lines = [l.strip() for l in Path(a.text_file).read_text(encoding="utf-8").splitlines() if l.strip()]
    elif a.text:
        lines = [a.text.strip()]
    else:
        raise SystemExit("Text is required (--text, --text-file or --jobs)")
    base = slugify(a.name or "line")
    return [{"id": base if len(lines) == 1 else f"{base}-{i:02d}", "text": t} for i, t in enumerate(lines, 1)]


def postprocess(raw: Path, outdir: Path, stem: str, formats: list[str]) -> dict:
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg"):
        return files
    wav = outdir / f"{stem}.wav"
    # loudnorm resamples to 192 kHz internally, so set the output rate back to the model's rate
    af = TRIM + ",loudnorm=I=-16:TP=-1.5:LRA=11"
    if run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", af, "-ar", str(SAMPLE_RATE), str(wav)],
           capture_output=True).returncode != 0:
        return files
    files["wav"] = wav.name
    for fmt in formats:
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        out = outdir / f"{stem}.{fmt}"
        if run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), *codec, str(out)], capture_output=True).returncode == 0:
            files[fmt] = out.name
    return files


def preview_page(outdir: Path, m: dict) -> None:
    rows = []
    for it in m["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        v = it.get("verify")
        vtxt = "" if not v else (" · Whisper OK" if v.get("ok") else f" · Whisper heard: {html.escape(v.get('heard', ''))}")
        rows.append(f"<tr><td>{html.escape(it['id'])}<br><small>seed {it['seed']}{vtxt}</small></td>"
                    f"<td>{html.escape(it['text'])}</td><td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td></tr>")
    voice = "built-in voice" if m["mode"] == "say" else f"cloned from {html.escape(Path(m['reference']['audio']).name)}"
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(m['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}td{padding:6px 10px;vertical-align:top}"
            "tr:nth-child(even){background:#f6f6f6}</style>"
            f"<h1>{html.escape(m['name'])}</h1><p>Fish Audio Drama 3 ({html.escape(Path(m['model']).name)}) · "
            f"{html.escape(m['backend'])} · {voice}</p><table>{''.join(rows)}</table>"
            "<p><small>Built with Fish Audio. Generated locally (Fish Audio Community License). "
            "Sharing this page also shares the text.</small></p>")
    (outdir / "index.html").write_text(page, encoding="utf-8")


def build_cmd(cli: str, a, backend: str, model: str, lines_file: str, out_dir: str, seed: int, ref_text: str | None) -> list[str]:
    cmd = [cli, "--task", "clon" if a.cmd == "clone" else "tts", "--family", "fish_drama3", "--backend", backend,
           "--mode", "offline", "--model", model, "--batch-text-file", lines_file, "--out-dir", out_dir,
           "--max-tokens", str(a.max_tokens), "--seed", str(seed), "--threads", str(a.threads),
           "--session-option", f"fish_drama3.context_length={a.context}"]
    if a.cmd == "clone":
        cmd += ["--voice-ref", str(Path(a.ref).resolve()), "--request-option", f"reference_text={ref_text}"]
    return cmd


def cmd_generate(a) -> int:
    jobs = load_jobs(a)
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    ref_text = None
    if a.cmd == "clone":
        ref_text = (Path(a.ref_text_file).read_text(encoding="utf-8").strip() if a.ref_text_file else (a.ref_text or "").strip())
        if not ref_text:
            raise SystemExit("Cloning needs the exact transcript of the reference (--ref-text or --ref-text-file)")
        if not Path(a.ref).is_file():
            raise SystemExit(f"Reference recording not found: {a.ref}")
    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    cli = find_cli(a.backend or os.environ.get("DRAMA3_BACKEND"))
    backend = a.backend or os.environ.get("DRAMA3_BACKEND") or backend_of(cli) or default_backend()
    model = find_model(a.model)
    name = slugify(a.name or jobs[0]["text"])

    if a.dry_run:
        say(f"Dry run: {len(jobs)} line(s) x {a.n} take(s), seeds {seeds}, backend {backend}")
        say(f"audiocpp_cli: {cli or 'NOT BUILT (run setup)'}")
        say(f"model:        {model if model and model.exists() else 'NOT DOWNLOADED (run setup)'}")
        for s in seeds:
            cmd = build_cmd(str(cli or "audiocpp_cli"), a, backend, str(model or gguf_name(DEFAULT_QUANT)),
                            "<tmp>/lines.txt", "<tmp>/out", s, ref_text)
            say("  " + " ".join(f"'{c}'" if (" " in c or not c) else c for c in cmd))
        say("lines.txt (one line per take):")
        for j in jobs:
            say(f"  {j['id']}: {j['text']}")
        say(f"Output would go to ./{a.out_dir or OUT_DEFAULT}/<time>-{name}/")
        return 0

    if not cli or not cli.exists():
        raise SystemExit("audio.cpp is not built. Run: setup")
    if not model or not model.exists():
        raise SystemExit("The Drama 3 model is not downloaded. Run: setup")
    if a.verify and not whisper_ready():
        raise SystemExit("--verify needs Whisper. Run: setup --whisper (plan), then with --yes")

    outdir = Path(a.out_dir or OUT_DEFAULT).resolve() / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")
    (outdir / "raw").mkdir(parents=True)
    say(f"Generating {len(jobs)} line(s) x {a.n} take(s) with Drama 3 on {backend} ...")
    items, timings = [], []
    for s in seeds:
        work = Path(tempfile.mkdtemp(prefix=f"drama3-{s}-"))
        try:
            lines = work / "lines.txt"
            # --batch-text-file splits on newlines, so newlines inside a line become spaces
            lines.write_text("\n".join(j["text"].replace("\n", " ").strip() for j in jobs) + "\n", encoding="utf-8")
            t0 = time.time()
            r = run(build_cmd(str(cli), a, backend, str(model), str(lines), str(work / "out"), s, ref_text),
                    capture_output=True, stdin=subprocess.DEVNULL)
            secs = round(time.time() - t0, 1)
            timings.append({"seed": s, "secs_incl_load": secs})
            log = (r.stdout or "") + (r.stderr or "")
            if "generation budget reached" in log:
                say("  warning: a line hit --max-tokens and may be cut off; raise --max-tokens or split the line")
            gpu_hidden = r.returncode != 0 and re.search(r"vkCreateInstance|no vulkan devices|ErrorInitializationFailed|"
                                                          r"CUDA driver|no CUDA-capable", log, re.I)
            if gpu_hidden:
                say("  GPU_NOT_VISIBLE: audio.cpp cannot reach the GPU. If an agent sandbox runs this command, run it\n"
                    "  outside the sandbox. Codex users can allow it permanently: see `codex-rule`.")
            for n, j in enumerate(jobs, 1):
                raw_src = work / "out" / f"line_{n}.wav"
                stem = f"{j['id']}-seed{s}"
                it = {"id": j["id"], "text": j["text"], "seed": s, "ok": raw_src.exists()}
                if raw_src.exists():
                    raw = outdir / "raw" / f"{stem}.wav"
                    shutil.move(str(raw_src), raw)
                    it["files"] = postprocess(raw, outdir, stem, a.formats)
                else:
                    it["error"] = ("GPU_NOT_VISIBLE: " if gpu_hidden else "") + log[-800:]
                items.append(it)
            say(f"  seed {s}: {sum(1 for i in items if i['seed'] == s and i['ok'])}/{len(jobs)} done ({secs} s incl. model load)")
        finally:
            shutil.rmtree(work, ignore_errors=True)

    if a.verify:
        ok_items = [i for i in items if i["ok"]]
        res = whisper([{"file": str(outdir / (i["files"].get("wav") or i["files"]["raw_wav"])), "text": i["text"],
                        "lang": a.lang} for i in ok_items], "check")
        for i, r in zip(ok_items, res):
            i["verify"] = r

    manifest = {"skill": SKILL, "skill_version": SKILL_VERSION, "created": dt.datetime.now().isoformat(timespec="seconds"),
                "name": name, "mode": a.cmd, "model": str(model), "backend": backend, "request": a.request or "",
                "reference": {"audio": str(Path(a.ref).resolve()), "transcript": ref_text} if a.cmd == "clone" else None,
                "settings": {"max_tokens": a.max_tokens, "context": a.context, "threads": a.threads},
                "seeds": seeds, "timings": timings,
                "post": {"enabled": bool(shutil.which("ffmpeg")), "trim": True, "fade_out_ms": 30, "loudness_lufs": -16,
                         "sample_rate": SAMPLE_RATE, "formats": ["wav", *a.formats]},
                "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, manifest)
    say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
    for i in ok:
        v = i.get("verify")
        tag = "" if not v else ("  [Whisper OK]" if v.get("ok") else f"  [Whisper heard: {v.get('heard', '')}]")
        say(f"  {i['id']} seed {i['seed']}: " + ", ".join(x for k, x in i["files"].items() if k != "raw_wav") + tag)
    if ok:
        say(f"  preview: {outdir / 'index.html'}")
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    script = Path(__file__)
    paths = sorted({str(script.resolve()), str(script.absolute())})
    say(f"# Save as ~/.codex/rules/{SKILL}.rules, then restart Codex.")
    say("# Lets Codex run this script outside its sandbox without asking, so audio.cpp can use the GPU.")
    for pth in paths:
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say('    justification = "Drama 3 runs on the GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def formats_arg(v: str) -> list[str]:
    return [x for x in v.split(",") if x in ("mp3", "ogg")]


def main() -> int:
    ap = argparse.ArgumentParser(prog="fish_drama3_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", "vulkan", "cuda", "cpu", "metal"], default="auto")
    s.add_argument("--quant", choices=list(QUANTS), help=f"GGUF quant (default {DEFAULT_QUANT}; Q2_K for cpu)")
    s.add_argument("--whisper", action="store_true", help="also download Whisper for --verify and transcribe")
    s.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1), help="parallel build jobs")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    t = sub.add_parser("transcribe", help="Whisper transcript of a reference recording")
    t.add_argument("ref")
    t.add_argument("--lang", help="language code (zh, en, ja ...); default: detect")

    sub.add_parser("codex-rule", help="print a Codex rule so the GPU works inside Codex")

    for kind in ("say", "clone"):
        g = sub.add_parser(kind, help="built-in voice" if kind == "say" else "clone a reference recording")
        g.add_argument("--text", help="the line to read (emotion tags such as [happy] go in front)")
        g.add_argument("--text-file", help="file with one line per row")
        g.add_argument("--jobs", help='JSON file: [{"id": "npc-01", "text": "..."}]')
        if kind == "clone":
            g.add_argument("--ref", required=True, help="reference recording (wav, 5-10 s, one speaker, clean)")
            g.add_argument("--ref-text", help="exact transcript of the reference")
            g.add_argument("--ref-text-file", help="file containing the transcript")
        g.add_argument("--name", help="short name for files and the output folder")
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--n", type=int, default=1, help="takes per line (1-10)")
        g.add_argument("--seed", type=int, help="first seed; others count up from it (default: random)")
        g.add_argument("--max-tokens", type=int, default=1500, help=f"max audio frames per chunk (~{TOKENS_PER_SEC}/s)")
        g.add_argument("--context", type=int, default=2048, help="fish_drama3.context_length (reference + text)")
        g.add_argument("--threads", type=int, default=min(os.cpu_count() or 4, 8))
        g.add_argument("--backend", choices=["vulkan", "cuda", "cpu", "metal"], help="must match the build (env DRAMA3_BACKEND)")
        g.add_argument("--model", help="GGUF path (env DRAMA3_MODEL)")
        g.add_argument("--out-dir", help=f"parent folder (default ./{OUT_DEFAULT})")
        g.add_argument("--formats", type=formats_arg, default=["mp3"], help="extra formats besides WAV: mp3, ogg")
        g.add_argument("--verify", action="store_true", help="transcribe each take with Whisper and compare")
        g.add_argument("--lang", help="language code for --verify (zh, en, ja ...)")
        g.add_argument("--dry-run", action="store_true", help="print the audio.cpp commands, write nothing")

    a = ap.parse_args()
    return {"doctor": cmd_doctor, "setup": cmd_setup, "transcribe": cmd_transcribe,
            "codex-rule": cmd_codex_rule}.get(a.cmd, cmd_generate)(a)


if __name__ == "__main__":
    sys.exit(main())
