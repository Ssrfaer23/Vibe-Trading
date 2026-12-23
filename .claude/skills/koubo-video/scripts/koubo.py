#!/usr/bin/env python3
"""koubo-video：口播稿 -> 配音 -> 字级对齐 -> 分镜 -> 渲染 -> 混音 -> 质检。

用法见 `koubo.py -h`，流程见 ../SKILL.md。除 setup 与 edge/cmd 配音外，全部离线运行。
"""
import argparse, difflib, hashlib, json, os, re, shlex, shutil, subprocess, sys, tarfile, tempfile
import urllib.request, wave
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
CACHE = Path(os.environ.get("KOUBO_CACHE", Path.home() / ".cache/koubo-video"))
MODELS, FONTS = CACHE / "models", CACHE / "fonts"
SR = 48000
REL = "https://github.com/k2-fsa/sherpa-onnx/releases/download/"
TTS_MODEL = "kokoro-multi-lang-v1_1"
ASR_MODEL = "sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17"
MODEL_URLS = {TTS_MODEL: "tts-models/", ASR_MODEL: "asr-models/"}
FONT_PKGS = {"noto-sans-sc": "5.3.2", "noto-serif-sc": "5.3.2"}
SIZES = {"9:16": (1080, 1920), "3:4": (1080, 1440), "16:9": (1920, 1080)}
CAPTION_MAX = {"9:16": 12, "3:4": 13, "16:9": 20}
LAYOUTS = {"title", "number", "list", "compare", "flow", "bars", "quote", "media", "presenter", "custom"}
TEXT_LAYOUTS = {"title", "list", "quote"}
DEFAULTS = {
    "title": "", "aspect": "9:16", "fps": 30, "theme": "night", "theme_tokens": {},
    "voice": {"engine": "kokoro", "voice": 3, "speed": 1.0, "gap": 0.25, "para_gap": 0.5, "cmd": ""},
    "bgm": None, "sfx": True, "ai_label": "", "presenter": None, "show_progress": True,
}
VIDEO_EXT = {".mp4", ".mov", ".webm", ".mkv", ".m4v"}


# ---------------------------------------------------------------- 基础
def die(msg):
    print(f"✗ {msg}", file=sys.stderr)
    sys.exit(1)


def run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode:
        die(f"命令失败：{' '.join(map(str, cmd))[:300]}\n{r.stderr[-1500:]}")
    return r


def load(path, hint=""):
    if not path.exists():
        die(f"缺少 {path}。{hint}")
    try:
        return json.loads(path.read_text("utf-8"))
    except json.JSONDecodeError as e:
        die(f"{path} 不是合法 JSON：{e}")


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf-8")


def project(d):
    cfg = json.loads(json.dumps(DEFAULTS))
    for k, v in load(d / "project.json", "先运行 init。").items():
        if isinstance(v, dict) and isinstance(cfg.get(k), dict):
            cfg[k].update(v)
        else:
            cfg[k] = v
    if cfg["aspect"] not in SIZES:
        die(f"aspect 只支持 {list(SIZES)}")
    return cfg


def numpy():
    try:
        import numpy as np
        return np
    except ImportError:
        die("缺少 numpy：pip install numpy sherpa-onnx pypinyin rjieba")


def read_audio(path, sr=SR):
    np = numpy()
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                       capture_output=True)
    if r.returncode:
        die(f"读不了音频 {path}：{r.stderr.decode()[-400:]}")
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def write_wav(path, x, sr=SR):
    np = numpy()
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1 if x.ndim == 1 else x.shape[1])
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def media_info(path):
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", path])
    return json.loads(r.stdout)


# ---------------------------------------------------------------- 稿件
def parse_script(d):
    """一行一句；空行分段；# 开头是备注；`显示文本 || 读音文本`；**重点词** 在字幕里高亮。"""
    p = d / "script.txt"
    if not p.exists():
        die(f"缺少 {p}")
    out, para = [], 0
    for raw in p.read_text("utf-8").splitlines():
        line = raw.strip()
        if not line:
            para += bool(out and out[-1]["para"] == para)
            continue
        if line.startswith("#"):
            continue
        shown, _, spoken = (s.strip() for s in line.partition("||"))
        text, marks, pos = "", [], 0
        for m in re.finditer(r"\*\*(.+?)\*\*", shown):
            text += shown[pos:m.start()]
            marks.append([len(text), len(text) + len(m[1])])
            text += m[1]
            pos = m.end()
        text += shown[pos:]
        out.append({"i": len(out) + 1, "para": para, "text": text, "marks": marks,
                    "spoken": (spoken or text).replace("**", "")})
    if not out:
        die("script.txt 里没有正文")
    return out


RISKY = ["国家级", "最高级", "全网第一", "全网最低", "稳赚", "保本", "零风险", "必涨", "包过", "根治", "永久有效",
         "百分之百有效", "加微信", "私信领取", "评论区领取"]


def cmd_check_script(a):
    lines = parse_script(a.dir)
    n = sum(len(re.findall(r"[\u4e00-\u9fff]|[A-Za-z]+|\d", s["spoken"])) for s in lines)
    print(f"{len(lines)} 句，约 {n} 字，预计 {n / 4.6:.0f} 秒（按每秒 4.6 字；以实际配音为准）")
    warn = []
    first = lines[0]["text"]
    if not re.search(r"[\d一二三四五六七八九十百千万两]|[？?]|不|没|别|却|但", first):
        warn.append(f"第 1 句没有数字、问题或反差，钩子可能偏弱：{first}")
    if re.search(r"大家好|今天给大家|欢迎来到|我是", first):
        warn.append("第 1 句是寒暄或自我介绍，建议直接给结论或冲突")
    for s in lines:
        if len(s["text"]) > 38:
            warn.append(f"第 {s['i']} 句 {len(s['text'])} 字，口播一口气念不完，建议拆开")
        for w in RISKY:
            if w in s["text"]:
                warn.append(f"第 {s['i']} 句出现高风险表达「{w}」，请人工确认是否合规")
        if s["spoken"] == s["text"] and re.search(r"\d{3,}|\d+\.\d+|[A-Z]{2,}\d", s["text"]):
            warn.append(f"第 {s['i']} 句有长数字/型号，建议用 `显示 || 读音` 写清读法：{s['text']}")
    for w in warn:
        print("  提醒：" + w)
    print("稿件检查完成" + ("" if warn else "，没有提醒"))


# ---------------------------------------------------------------- 语音
def model_dir(name):
    p = MODELS / name
    if not p.exists():
        die(f"缺少模型 {name}，先运行：koubo.py setup")
    return p


_tts = _asr = None


def kokoro(text, voice, speed):
    global _tts
    import sherpa_onnx as so
    if _tts is None:
        m = model_dir(TTS_MODEL)
        c = so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(
            kokoro=so.OfflineTtsKokoroModelConfig(
                model=str(m / "model.onnx"), voices=str(m / "voices.bin"), tokens=str(m / "tokens.txt"),
                data_dir=str(m / "espeak-ng-data"), lexicon=f"{m}/lexicon-us-en.txt,{m}/lexicon-zh.txt"),
            num_threads=min(4, os.cpu_count() or 1)),
            rule_fsts=",".join(str(m / f) for f in ("date-zh.fst", "phone-zh.fst", "number-zh.fst")))
        _tts = so.OfflineTts(c)
    g = _tts.generate(text, sid=int(voice), speed=float(speed))
    return numpy().array(g.samples, dtype="float32"), g.sample_rate


def synth(text, v, out):
    """合成一句到 out（wav，48k 单声道，掐掉首尾静音）。"""
    np = numpy()
    tmp = out.with_suffix(".raw.wav")
    if v["engine"] == "kokoro":
        x, sr = kokoro(text, v["voice"], v["speed"])
        write_wav(tmp, x, sr)
    elif v["engine"] == "edge":
        tmp = out.with_suffix(".raw.mp3")
        rate = f"{round((float(v['speed']) - 1) * 100):+d}%"
        voice = v["voice"] if isinstance(v["voice"], str) else "zh-CN-YunxiNeural"
        run([sys.executable, "-m", "edge_tts", "--voice", voice, f"--rate={rate}", "--text", text, "--write-media", tmp])
    elif v["engine"] == "cmd":
        if "{out}" not in v["cmd"]:
            die("voice.cmd 需要包含 {out}，并用 {text} 或 {text_file} 接收文本")
        tf = out.with_suffix(".txt")
        tf.write_text(text, "utf-8")
        run([p.format(text=text, text_file=tf, out=tmp, voice=v["voice"], speed=v["speed"]) for p in shlex.split(v["cmd"])])
    else:
        die(f"未知配音引擎 {v['engine']}（kokoro / edge / cmd；自己录音用 voice --audio）")
    x = read_audio(tmp)
    tmp.unlink()
    loud = np.flatnonzero(np.abs(x) > 0.012)
    if not len(loud):
        die(f"这句合成出来是静音：{text}")
    x = x[max(0, loud[0] - int(.03 * SR)): loud[-1] + int(.08 * SR)]
    f = int(.01 * SR)
    x[:f] *= np.linspace(0, 1, f)
    x[-f:] *= np.linspace(1, 0, f)
    write_wav(out, x)


def recognize(x16):
    """返回 [(字符, 开始秒)]，按静音切成 ≤18 秒的块。"""
    global _asr
    np = numpy()
    import sherpa_onnx as so
    if _asr is None:
        m = model_dir(ASR_MODEL)
        _asr = so.OfflineRecognizer.from_sense_voice(model=str(m / "model.int8.onnx"), tokens=str(m / "tokens.txt"),
                                                     language="zh", use_itn=False, num_threads=min(4, os.cpu_count() or 1))
    out, pos, lim = [], 0, 18 * 16000
    while pos < len(x16):
        end = len(x16)
        if end - pos > lim:
            lo = pos + lim // 2
            seg = np.abs(x16[lo:pos + lim])
            w = 1600
            e = [seg[k:k + w].mean() for k in range(0, len(seg) - w, w // 2)]
            end = lo + int(np.argmin(e)) * (w // 2) + w // 2
        st = _asr.create_stream()
        st.accept_waveform(16000, np.concatenate([x16[pos:end], np.zeros(4800, dtype="float32")]))
        _asr.decode_stream(st)
        toks, ts = st.result.tokens, list(st.result.timestamps)
        if toks and len(ts) != len(toks):
            die("识别模型没有返回时间戳，请重新运行 setup")
        for k, tok in enumerate(toks):
            tok = tok.replace("@@", "").strip()
            t0 = ts[k]
            t1 = ts[k + 1] if k + 1 < len(ts) else t0 + .2
            for j, ch in enumerate(tok):
                out.append((ch.lower(), pos / 16000 + t0 + (min(t1, t0 + .6) - t0) * j / len(tok)))
        pos = end
    return out


def keys(chars):
    try:
        from pypinyin import lazy_pinyin
    except ImportError:
        return list(chars)
    return [lazy_pinyin(c)[0] if "\u4e00" <= c <= "\u9fff" else c for c in chars]


def is_word(c):
    return c.isalnum()


def align(texts, heard, bounds=None):
    """把已知文本对到识别结果上。返回每句 (每字符开始时间, 实测锚点比例, 可疑片段)。

    只有真正匹配上的字才算实测，其余在相邻锚点之间插值。
    """
    flat = [(s, k, c.lower()) for s, t in enumerate(texts) for k, c in enumerate(t) if is_word(c)]
    sm = difflib.SequenceMatcher(None, keys([c for *_, c in flat]), keys([c for c, _ in heard]), autojunk=False)
    times, hit = [None] * len(flat), [False] * len(flat)
    for i, j, n in sm.get_matching_blocks():
        for k in range(n):
            times[i + k], hit[i + k] = heard[j + k][1], True
    if bounds:
        first, last = {}, {}
        for n, (s, *_ ) in enumerate(flat):
            first.setdefault(s, n)
            last[s] = n
        for s in first:
            lo, hi = bounds[s]
            for n in range(first[s], last[s] + 1):
                if times[n] is not None and not lo - .05 <= times[n] <= hi:
                    times[n], hit[n] = None, False
            if times[first[s]] is None:
                times[first[s]] = lo
    known = [n for n, t in enumerate(times) if t is not None]
    if not known:
        die("音频和稿子完全对不上，确认录音与 script.txt 是同一份内容")
    for n in range(len(times)):
        if times[n] is None:
            a = max((k for k in known if k < n), default=None)
            b = min((k for k in known if k > n), default=None)
            if a is None:
                times[n] = max(0, times[b] - .2 * (b - n))
            elif b is None:
                times[n] = times[a] + .2 * (n - a)
            else:
                times[n] = times[a] + (times[b] - times[a]) * (n - a) / (b - a)
    res = []
    for s, t in enumerate(texts):
        idx = [n for n, f in enumerate(flat) if f[0] == s]
        ct, m = [None] * len(t), 0
        for n in idx:
            ct[flat[n][1]] = times[n]
            m += hit[n]
        prev = times[idx[0]] if idx else 0
        for k in range(len(t)):
            prev = ct[k] = max(prev, ct[k]) if ct[k] is not None else prev
        bad = "".join(flat[n][2] if not hit[n] else " " for n in idx).split()
        res.append((ct, m / max(1, len(idx)), [b for b in bad if len(b) >= 2]))
    return res


def cmd_voice(a):
    d, cfg, lines = a.dir, project(a.dir), parse_script(a.dir)
    np, v = numpy(), cfg["voice"]
    b = d / "build"
    if a.audio:
        src = Path(a.audio)
        x = read_audio(src)
        write_wav(b / "voice.wav", x)
        heard = recognize(read_audio(src, 16000))
        rows = align([s["text"] for s in lines], heard)
        dur, src_note = len(x) / SR, "recording"
        starts = [r[0][next((k for k, c in enumerate(s["text"]) if is_word(c)), 0)] for s, r in zip(lines, rows)]
        for k, (s, r) in enumerate(zip(lines, rows)):
            nxt = starts[k + 1] if k + 1 < len(lines) else dur
            s.update(start=starts[k], end=min(nxt, max(r[0]) + .45))
    else:
        parts, cur = [], 0.15
        parts.append(np.zeros(int(cur * SR), dtype="float32"))
        for k, s in enumerate(lines):
            h = hashlib.sha1(json.dumps([v["engine"], v["voice"], v["speed"], v["cmd"], s["spoken"]]).encode()).hexdigest()[:14]
            f = b / "tts" / f"{h}.wav"
            if not f.exists():
                f.parent.mkdir(parents=True, exist_ok=True)
                synth(s["spoken"], v, f)
            x = read_audio(f)
            s["start"], s["end"] = cur, cur + len(x) / SR
            gap = 0 if k + 1 == len(lines) else v["gap"] if lines[k + 1]["para"] == s["para"] else v["para_gap"]
            parts += [x, np.zeros(int(gap * SR), dtype="float32")]
            cur = sum(map(len, parts)) / SR
        x = np.concatenate(parts + [np.zeros(int(.4 * SR), dtype="float32")])
        write_wav(b / "voice.wav", x)
        dur, src_note = len(x) / SR, v["engine"]
        rows, full = [], read_audio(b / "voice.wav", 16000)
        for s in lines:
            seg = full[int(s["start"] * 16000): int(s["end"] * 16000)]
            heard = [(c, t + s["start"]) for c, t in recognize(seg)]
            rows += align([s["text"]], heard or [("", s["start"])], [(s["start"], s["end"])])
    print(f"配音 {dur:.1f} 秒（{src_note}），{sum(len(s['text']) for s in lines) / dur:.1f} 字/秒")
    for s, (ct, ratio, bad) in zip(lines, rows):
        s.update(chars=[round(t, 3) for t in ct], match=round(ratio, 3), start=round(s["start"], 3), end=round(s["end"], 3))
        flag = ""
        if ratio < .8:
            flag = f"  ← 请试听：匹配 {ratio:.0%}，未对上 {'、'.join(bad) or '零散字'}（可能读错，也可能是数字/英文写法不同）"
        print(f"  s{s['i']:<2} {s['start']:6.2f}-{s['end']:6.2f}  {s['text']}{flag}")
    save(b / "timing.json", {"duration": round(dur, 3), "source": src_note, "sentences": lines})
    write_srt(b / "subtitles.srt", captions(lines, cfg["aspect"]))
    print(f"→ {b / 'voice.wav'}\n→ {b / 'timing.json'}\n→ {b / 'subtitles.srt'}")


def cmd_audition(a):
    cfg = project(a.dir)
    text = parse_script(a.dir)[0]["spoken"]
    for name in a.voices.split(","):
        out = a.dir / "build/audition" / f"{cfg['voice']['engine']}-{name}.wav"
        out.parent.mkdir(parents=True, exist_ok=True)
        synth(text, {**cfg["voice"], "voice": int(name) if name.isdigit() else name}, out)
        print("→", out)


# ---------------------------------------------------------------- 字幕
PUNCT = "，。！？；：、,.!?;:…—"


def captions(lines, aspect):
    """按标点、再按词边界切成单行字幕，时间取自逐字时间。"""
    lim = CAPTION_MAX[aspect]
    try:
        import rjieba
        cut = rjieba.cut
    except ImportError:
        cut = lambda s: re.findall(r"[A-Za-z0-9.%+-]+|.", s)
    width = lambda s: sum(1 if ord(c) > 255 else .55 for c in s)
    out = []
    for s in lines:
        spans, st = [], 0
        t = s["text"]
        for k, c in enumerate(t):
            decimal = c in ".," and 0 < k < len(t) - 1 and t[k - 1].isalnum() and t[k + 1].isalnum()
            if c in PUNCT and not decimal:
                spans.append((st, k))
                st = k + 1
        spans.append((st, len(t)))
        spans = [p for p in spans if t[p[0]:p[1]].strip()]
        merged = []
        for p in spans:
            if merged and width(t[merged[-1][0]:p[1]]) <= lim * .75 and min(width(t[slice(*merged[-1])]), width(t[slice(*p)])) <= 3:
                merged[-1] = (merged[-1][0], p[1])
            else:
                merged.append(p)
        pieces = []
        for x0, x1 in merged:
            w = width(t[x0:x1])
            n = max(1, -(-w // lim))
            goal, acc, cur = w / n, 0, x0
            pos = x0
            for word in cut(t[x0:x1]):
                ww = width(word)
                if acc and n > 1 and (acc + ww / 2 > goal or acc + ww > lim):
                    pieces.append((cur, pos))
                    cur, acc, n = pos, 0, n - 1
                pos += len(word)
                acc += ww
            pieces.append((cur, x1))
        for n, (x0, x1) in enumerate(pieces):
            raw = t[x0:x1]
            x0 += len(raw) - len(raw.lstrip())
            raw = re.sub(r"[，、；：](?=.)", " ", raw.strip())
            end = s["chars"][pieces[n + 1][0]] if n + 1 < len(pieces) else s["end"] + .12
            out.append({"t0": round(s["chars"][x0] if n else s["start"], 3), "t1": round(end, 3), "text": raw,
                        "marks": [[max(0, m0 - x0), min(len(raw), m1 - x0)] for m0, m1 in s["marks"] if m1 > x0 and m0 < x0 + len(raw)]})
    for p, q in zip(out, out[1:]):
        p["t1"] = min(p["t1"], q["t0"])
    return out


def write_srt(path, caps):
    f = lambda t: f"{int(t // 3600):02}:{int(t // 60 % 60):02}:{int(t % 60):02},{int(round(t % 1 * 1000)) % 1000:03}"
    path.write_text("\n".join(f"{i}\n{f(c['t0'])} --> {f(c['t1'])}\n{c['text']}\n" for i, c in enumerate(caps, 1)), "utf-8")


# ---------------------------------------------------------------- 分镜
def compile_board(d, cfg, strict=True):
    """把 storyboard.json 里的文字锚点换算成秒，返回 (引擎数据, 错误, 提醒)。"""
    tm = load(d / "build/timing.json", "先运行 voice。")
    now = [s["text"] for s in parse_script(d)]
    if now != [s["text"] for s in tm["sentences"]]:
        die("script.txt 在配音之后改过，时间已失效：重新运行 voice")
    sb = load(d / "storyboard.json", "先写分镜，格式见 references/storyboard.md。")
    sents, scenes, err, warn, cues = tm["sentences"], sb.get("scenes", []), [], [], []
    if not scenes:
        die("storyboard.json 没有 scenes")
    want = 1
    for sc in scenes:
        sid = sc.setdefault("id", f"scene{want}")
        f, t = sc.get("from"), sc.get("to", sc.get("from"))
        if not isinstance(f, int) or f != want or t < f or t > len(sents):
            err.append(f"[{sid}] 句子范围 {f}-{t} 不连续，应从第 {want} 句开始，且不超过第 {len(sents)} 句")
            return None, err, warn
        sc["to"], want = t, t + 1
        sc["start"] = 0 if f == 1 else round(max(sents[f - 2]["end"] - .05, sents[f - 1]["start"] - .22), 3)
        if sc.get("layout") not in LAYOUTS:
            err.append(f"[{sid}] 未知 layout：{sc.get('layout')}，可用 {sorted(LAYOUTS)}")
    if want != len(sents) + 1:
        err.append(f"第 {want}-{len(sents)} 句没有分镜")
    for p, q in zip(scenes, scenes[1:] + [{"start": tm["duration"]}]):
        p["end"] = q["start"]

    def anchor(sc, spec):
        m = re.fullmatch(r"s(\d+)(?::(.+))?", spec)
        lo, hi, word = (int(m[1]), int(m[1]), m[2]) if m else (sc["from"], sc["to"], spec)
        if lo < sc["from"] or hi > sc["to"]:
            err.append(f"[{sc['id']}] 锚点「{spec}」不在本镜的句子里")
            return None
        if not word:
            return sents[lo - 1]["start"]
        for s in sents[lo - 1:hi]:
            k = s["text"].find(word)
            if k >= 0:
                return s["chars"][k]
        err.append(f"[{sc['id']}] 锚点「{spec}」在第 {lo}-{hi} 句里找不到，要照抄稿子里的字")

    def walk(sc, node, key=""):
        if isinstance(node, dict):
            if "at" in node:
                t = anchor(sc, str(node["at"]))
                if t is not None:
                    node["t"] = round(t, 3)
                    ev.append(node["t"])
                    if node.get("sfx") is not False:
                        cues.append([node["t"], node.get("sfx") or ("hit" if sc["layout"] == "number" else "pop")])
            for k, x in node.items():
                walk(sc, x, k)
        elif isinstance(node, list):
            for x in node:
                walk(sc, x, key)
        if key == "src" and isinstance(node, str):
            assets.append((sc, node))

    events, assets = [], []
    for sc in scenes:
        ev = []
        walk(sc, sc.get("props", {}))
        events += [sc["start"]] + ev
        if sc["start"] > 0 and sc.get("sfx") is not False:
            cues.append([sc["start"], "whoosh"])
        dur = sc["end"] - sc["start"]
        marks = sorted({sc["start"], *ev, sc["end"]})
        gap = max(y - x for x, y in zip(marks, marks[1:]))
        if gap > 5.5 and sc["layout"] not in ("media", "presenter", "custom"):
            warn.append(f"[{sc['id']}] 有 {gap:.1f} 秒没有新的画面变化，加锚点或拆镜")
        if ev and min(ev) - sc["start"] > 1.5 and sc["layout"] in ("title", "list", "flow", "compare", "quote", "bars") and not sc["props"].get("title"):
            warn.append(f"[{sc['id']}] 开场空台 {min(ev) - sc['start']:.1f} 秒，加 title，或让第一个元素更早出现")
        if dur < 1.2:
            warn.append(f"[{sc['id']}] 只有 {dur:.1f} 秒，观众来不及看")
        if not sc.get("job"):
            warn.append(f"[{sc['id']}] 没写 job（这一镜要让观众看懂什么）")
        if sc["layout"] in ("number", "bars") and not sc.get("props", {}).get("source"):
            warn.append(f"[{sc['id']}] 展示了数据但没有 source，核实出处后补上")
        for txt in texts(sc.get("props", {})):
            for s in sents[sc["from"] - 1:sc["to"]]:
                if len(txt) >= 12 and txt.strip(PUNCT) == s["text"].strip(PUNCT):
                    warn.append(f"[{sc['id']}] 画面文字照搬整句口播，和字幕重复：{txt}")
        if sc["layout"] == "custom" and not (d / "scenes" / f"{sc.get('props', {}).get('module')}.js").exists():
            err.append(f"[{sc['id']}] 缺少自定义镜头 scenes/{sc.get('props', {}).get('module')}.js")
        if sc["layout"] == "presenter" and not cfg["presenter"]:
            err.append(f"[{sc['id']}] 用了 presenter 版式，但 project.json 没有配置 presenter.src")
    for x, y, z in zip(scenes, scenes[1:], scenes[2:]):
        if x["layout"] == y["layout"] == z["layout"] and x["layout"] not in ("custom", "media"):
            warn.append(f"[{x['id']}→{z['id']}] 连续三镜都是 {x['layout']}，会像 PPT")
    share = sum(s["end"] - s["start"] for s in scenes if s["layout"] in TEXT_LAYOUTS) / tm["duration"]
    if share > .55:
        warn.append(f"纯文字版式占 {share:.0%}，补图表、流程、实拍或截图")
    missing = []
    for sc, src in assets:
        if not (d / src).exists():
            missing.append(src)
            (err if strict else warn).append(f"[{sc['id']}] 素材不存在：{src}")
    last, picked = -9, []
    for t, name in sorted(cues, key=lambda c: (c[0], c[1] != "whoosh")):
        if t - last >= .9:
            picked.append([round(t, 3), name])
            last = t
    w, h = SIZES[cfg["aspect"]]
    data = {"width": w, "height": h, "fps": cfg["fps"], "duration": tm["duration"], "title": cfg["title"], "aspect": cfg["aspect"],
            "theme": cfg["theme"], "theme_tokens": cfg["theme_tokens"], "ai_label": cfg["ai_label"], "presenter": cfg["presenter"],
            "show_progress": cfg["show_progress"], "captions": captions(sents, cfg["aspect"]), "scenes": scenes,
            "cues": picked if cfg["sfx"] else [], "events": sorted(set(events)),
            "sentences": [{k: x[k] for k in ("i", "text", "start", "end", "chars")} for x in sents], "missing": missing, "videos": {}}
    return data, err, warn


def texts(node):
    if isinstance(node, dict):
        for k, x in node.items():
            if k in ("text", "title", "label", "note", "sub"):
                yield from [x] if isinstance(x, str) else texts(x)
            elif isinstance(x, (dict, list)):
                yield from texts(x)
    elif isinstance(node, list):
        for x in node:
            yield from texts(x)


def report(err, warn):
    for e in err:
        print("  ✗ " + e)
    for w in warn:
        print("  提醒：" + w)


def cmd_lint(a):
    cfg = project(a.dir)
    data, err, warn = compile_board(a.dir, cfg, not a.allow_missing)
    if data:
        for s in data["scenes"]:
            print(f"  {s['start']:6.2f}-{s['end']:6.2f}  {s['id']:<12} {s['layout']:<9} {s.get('job', '')}")
    report(err, warn)
    if err:
        die(f"{len(err)} 个错误，修完再往下走")
    print(f"分镜通过：{len(data['scenes'])} 镜，{len(data['events'])} 个画面事件，{len(warn)} 条提醒")


def cmd_shotlist(a):
    """列出还没有的素材，以及要交给生图/生视频工具的提示词。"""
    data, err, _ = compile_board(a.dir, project(a.dir), False)
    if not data:
        report(err, [])
        die("分镜有结构错误")
    out = ["# 待补素材清单", "", "> 生成类素材会产生费用。先让用户确认条数、工具和预算，再去生成；文件按下面的路径放好。", ""]
    for sc in data["scenes"]:
        p = sc.get("props", {})
        if p.get("src") in data["missing"]:
            g = p.get("gen", {})
            say = "".join(s["text"] for s in load(a.dir / "build/timing.json")["sentences"][sc["from"] - 1:sc["to"]])
            out += [f"## {p['src']}", f"- 镜头：{sc['id']}，{sc['end'] - sc['start']:.1f} 秒，画幅 {data['aspect']}", f"- 口播：{say}",
                    f"- 要看懂：{sc.get('job', '')}", f"- 来源建议：{g.get('from', '实拍 / 截图 / 免版权图库 / AI 生成')}"]
            if g.get("prompt"):
                out += ["- 提示词：", "", "```text", g["prompt"], "```"]
            out.append("")
    f = a.dir / "build/shotlist.md"
    f.write_text("\n".join(out), "utf-8")
    print(f"{len(data['missing'])} 个素材待补 → {f}")


# ---------------------------------------------------------------- 渲染
def frames_of(d, src, fps, width):
    """视频素材拆成逐帧 jpg，保证每次渲染一致。"""
    f = d / src
    st = f.stat()
    out = d / "build/frames" / hashlib.sha1(f"{src}{st.st_size}{st.st_mtime_ns}{fps}{width}".encode()).hexdigest()[:12]
    if not (out / "ok").exists():
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps={fps},scale='min({width},iw)':-2", "-q:v", "3", out / "%06d.jpg"])
        (out / "ok").write_text("")
    return {"dir": str(out.relative_to(d)), "count": len(list(out.glob("*.jpg")))}


def prepare(a):
    cfg = project(a.dir)
    data, err, warn = compile_board(a.dir, cfg, not getattr(a, "allow_missing", False))
    report(err, [] if a.cmd == "render" else warn)
    if err:
        die("先修好上面的错误（运行 lint）")
    srcs = {p["src"] for s in data["scenes"] if (p := s.get("props", {})).get("src")}
    if cfg["presenter"]:
        if not (a.dir / cfg["presenter"]["src"]).exists():
            die(f"presenter 素材不存在：{cfg['presenter']['src']}")
        srcs.add(cfg["presenter"]["src"])
    for s in srcs:
        if Path(s).suffix.lower() in VIDEO_EXT and s not in data["missing"]:
            data["videos"][s] = frames_of(a.dir, s, cfg["fps"], data["width"])
    x = numpy().abs(read_audio(a.dir / "build/voice.wav", 8000))
    data["wave"] = [round(float(x[k:k + 160].max()), 2) for k in range(0, len(x), 160)]  # 每秒 50 个峰值，供自定义镜头用
    save(a.dir / "build/data.json", data)
    return cfg, data


def node(a, *args):
    if not FONTS.exists():
        die("缺少字体，先运行：koubo.py setup")
    env = {**os.environ, "KOUBO_FONTS": str(FONTS)}
    r = subprocess.run(["node", str(SKILL / "scripts/render.cjs"), *map(str, args)], env=env)
    if r.returncode:
        die("渲染器报错，见上方输出")


def cmd_stills(a):
    _, data = prepare(a)
    out = a.dir / "build/stills"
    shutil.rmtree(out, ignore_errors=True)
    if a.at:
        ts = [float(x) for x in a.at.split(",")]
    else:  # 每镜取：最后一个元素就位后；长镜再加中点
        ts = []
        for s in data["scenes"]:
            e = [t for t in data["events"] if s["start"] < t < s["end"]]
            ts.append(min(s["end"] - .1, (e[-1] if e else s["start"]) + 1.0))
            if s["end"] - s["start"] > 5:
                ts.append((s["start"] + s["end"]) / 2)
        ts = sorted({0.0, *(round(t, 2) for t in ts)})
    node(a, "stills", a.dir.resolve(), out.resolve(), ",".join(map(str, ts)))
    sheet(sorted(out.glob("*.jpg")), a.dir / "build/storyboard.jpg", data)
    audit = load(out / "audit.json")
    for x in audit:
        print("  版面：" + x)
    print(f"{len(ts)} 张样图，版面问题 {len(audit)} 个 → {a.dir / 'build/storyboard.jpg'}")


def sheet(files, out, data):
    if not files:
        die("没有可拼的图")
    cols = 6 if data["width"] < data["height"] else 4
    w = 320 if cols == 6 else 480
    rows = -(-len(files) // cols)
    with tempfile.TemporaryDirectory() as td:
        for i, f in enumerate(files):
            os.symlink(f.resolve(), f"{td}/{i:04}.jpg")
        run(["ffmpeg", "-y", "-v", "error", "-framerate", "1", "-i", f"{td}/%04d.jpg", "-vf",
             f"scale={w}:-2,tile={cols}x{rows}:padding=12:margin=12:color=0x888888", "-frames:v", "1", "-q:v", "3", out])


def cmd_render(a):
    cfg, data = prepare(a)
    silent = a.dir / "build" / ("draft.mp4" if a.draft else "video.mp4")
    node(a, "video", a.dir.resolve(), silent.resolve(), a.workers or max(1, min(6, os.cpu_count() or 2)), "draft" if a.draft else "final")
    mix(a.dir, cfg, data)
    out = a.dir / "output" / ("draft.mp4" if a.draft else "final.mp4")
    out.parent.mkdir(exist_ok=True)
    if out.exists() and not a.draft:  # 不覆盖已交付的成片
        n = 2
        while (out.parent / f"final-v{n}.mp4").exists():
            n += 1
        out = out.parent / f"final-v{n}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", a.dir / "build/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])
    if not a.draft:
        shutil.copy(a.dir / "build/subtitles.srt", out.with_suffix(".srt"))
        node(a, "stills", a.dir.resolve(), (a.dir / "build/cover").resolve(), str(a.cover))
        shutil.copy(next((a.dir / "build/cover").glob("*.jpg")), out.with_name(out.stem + "-cover.jpg"))
    print("→", out)


def cmd_preview(a):
    cfg, data = prepare(a)
    mix(a.dir, cfg, data)
    node(a, "preview", a.dir.resolve(), a.port)


# ---------------------------------------------------------------- 声音
def sfx(name):
    np = numpy()
    rng = np.random.default_rng(7)
    t = lambda s: np.arange(int(s * SR)) / SR
    if name == "whoosh":
        x = t(.42)
        n = rng.normal(size=len(x))
        k = np.ones(48) / 48
        n = np.convolve(n, k, "same") - np.convolve(n, np.ones(400) / 400, "same")
        return n * np.sin(np.pi * x / .42) ** 2 * 1.1
    if name == "pop":
        x = t(.13)
        return np.sin(2 * np.pi * (420 * x + 1500 * x ** 2)) * np.exp(-x * 34) * np.minimum(1, x * 500) * .5
    if name == "tick":
        x = t(.05)
        return np.sin(2 * np.pi * 1900 * x) * np.exp(-x * 110) * np.minimum(1, x * 900) * .35
    if name == "hit":
        x = t(.55)
        return (np.sin(2 * np.pi * (62 * x + 9 * (1 - np.exp(-x * 26)))) * np.exp(-x * 8) * .8
                + rng.normal(size=len(x)) * np.exp(-x * 90) * .12) * np.minimum(1, x * 300)
    if name == "ding":
        x = t(.9)
        return sum(np.sin(2 * np.pi * f * x) * g for f, g in ((880, .3), (1320, .16), (1760, .08))) * np.exp(-x * 5) * np.minimum(1, x * 300)
    die(f"未知音效 {name}（whoosh / pop / tick / hit / ding，或在 project 的 sfx/ 下放 {name}.wav）")


def synth_bgm(n):
    """极简铺底：四个柔和和弦循环。只求不抢人声；要风格请换自己的曲子。"""
    np = numpy()
    out, bar = np.zeros(n + SR * 8), 4 * SR
    x = np.arange(bar + SR) / SR
    env = np.minimum(1, x / .9) * np.minimum(1, np.maximum(0, (len(x) / SR - x)) / 1.0)
    for i, p in enumerate(range(0, n, bar)):
        for f in ((220, 261.63, 329.63), (174.61, 220, 261.63), (130.81, 196, 329.63), (196, 246.94, 293.66))[i % 4]:
            out[p:p + len(x)] += (np.sin(2 * np.pi * f * x) + .25 * np.sin(2 * np.pi * 2 * f * x + .4)) * env * .12
        for b in range(8):
            f = (440, 523.25, 659.25, 523.25)[b % 4] * (1, .7937, .75, .8909)[i % 4]
            y = np.arange(int(.45 * SR)) / SR
            q = p + b * SR // 2
            out[q:q + len(y)] += np.sin(2 * np.pi * f * y) * np.exp(-y * 9) * np.minimum(1, y * 200) * .07
    return out[:n]


def loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    i, p = re.search(r"I:\s+(-?[\d.]+|-inf)", tail), re.search(r"Peak:\s+(-?[\d.]+|-inf)", tail)
    if not i or not p:
        die(f"测不出响度：{path}")
    return float(i[1]), float(p[1])


def mix(d, cfg, data):
    np = numpy()
    v = read_audio(d / "build/voice.wav")
    n = int(data["duration"] * SR)
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    rms = np.sqrt(np.mean(v[np.abs(v) > .01] ** 2))
    v = v * (.1 / rms)
    out = v.copy()
    for t, name in data["cues"]:
        f = d / "sfx" / f"{name}.wav"
        s = read_audio(f) if f.exists() else sfx(name)
        p = max(0, int((t - (.2 if name == "whoosh" else .02)) * SR))
        s = s[:n - p]
        out[p:p + len(s)] += s * .14
    bgm = cfg["bgm"]
    if bgm:
        b = synth_bgm(n) if bgm.get("src") == "synth" else read_audio(d / bgm["src"])
        b = np.tile(b, -(-n // len(b)))[:n]
        b = b * (.1 / np.sqrt(np.mean(b ** 2)))
        w = SR // 20
        lv = np.sqrt(np.convolve(v ** 2, np.ones(w) / w, "same")) > .012
        duck = np.convolve(np.where(lv, 1.0, 0.0), np.hanning(SR // 2) / np.hanning(SR // 2).sum(), "same") if n < 4e6 else None
        if duck is None:  # 长片降采样算包络，避免卷积过慢
            q = lv[::480].astype(float)
            duck = np.interp(np.arange(n), np.arange(len(q)) * 480, np.convolve(q, np.hanning(50) / np.hanning(50).sum(), "same"))
        g = 10 ** (float(bgm.get("db", -22)) / 20)
        fade = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (1.2 * SR))
        out += b * g * (1.8 - .8 * np.clip(duck, 0, 1)) * fade
    pre = d / "build/premix.wav"
    write_wav(pre, out / max(1, np.abs(out).max() / .98))
    gain = 0.0
    for _ in range(2):  # 限幅会吃掉一点响度，补一次
        lo, _ = loudness(d / "build/mix.wav") if gain else loudness(pre)
        gain += -14 - lo
        run(["ffmpeg", "-y", "-v", "error", "-i", pre, "-af", f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.79:level=false:attack=3:release=60,aresample={SR},pan=stereo|c0=c0|c1=c0",
             d / "build/mix.wav"])


# ---------------------------------------------------------------- 质检
def cmd_qa(a):
    cfg, tm = project(a.dir), load(a.dir / "build/timing.json")
    f = Path(a.file) if a.file else max((a.dir / "output").glob("final*.mp4"), key=lambda p: p.stat().st_mtime, default=None)
    if not f or not f.exists():
        die("没有找到成片，先运行 render")
    info, rows, bad = media_info(f), [], 0

    def row(name, ok, detail):
        nonlocal bad
        bad += not ok
        rows.append(f"{'✓' if ok else '✗'} {name}：{detail}")

    vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not vs or not any(s["codec_type"] == "audio" for s in info["streams"]):
        die("成片缺少视频轨或音频轨")
    w, h = SIZES[cfg["aspect"]]
    dur = float(info["format"]["duration"])
    row("画幅", (vs["width"], vs["height"]) == (w, h), f"{vs['width']}×{vs['height']}")
    row("时长", abs(dur - tm["duration"]) < .25, f"{dur:.2f} 秒，配音 {tm['duration']:.2f} 秒")
    lo, pk = loudness(f)
    row("响度", abs(lo + 14) <= 1, f"{lo:.1f} LUFS（目标 -14）")
    row("真峰值", pk <= -1, f"{pk:.1f} dBTP（上限 -1）")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-vf", "scale=360:-2,freezedetect=n=0.0006:d=2.5,blackdetect=d=0.3:pix_th=0.05",
                        "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    fr = re.findall(r"freeze_start: ([\d.]+)", r)
    bl = re.findall(r"black_start:([\d.]+)", r)
    row("静止画面", not fr, "无 ≥2.5 秒静止" if not fr else "从 " + "、".join(fr) + " 秒开始静止")
    row("黑屏", not bl, "无" if not bl else "从 " + "、".join(bl) + " 秒开始")
    text = "".join(s["text"] for s in tm["sentences"])
    heard = recognize(read_audio(f, 16000))
    ka = keys([c.lower() for c in text if is_word(c)])
    m = sum(b.size for b in difflib.SequenceMatcher(None, ka, keys([c for c, _ in heard]), autojunk=False).get_matching_blocks())
    row("成片回听", m / len(ka) >= .85, f"混音后仍能识别出 {m / len(ka):.0%} 的稿件（数字和英文写法不同会拉低）")
    q = a.dir / "build/qa"
    shutil.rmtree(q, ignore_errors=True)
    q.mkdir(parents=True)
    n = 24
    run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps={n}/{dur:.3f}", "-frames:v", n, "-q:v", "3", q / "%04d.jpg"])
    sheet(sorted(q.glob("*.jpg")), a.dir / "build/qa-sheet.jpg", {"width": w, "height": h})
    print(f"质检 {f}\n  " + "\n  ".join(rows))
    print(f"→ {a.dir / 'build/qa-sheet.jpg'}（逐格看；机器检查不能代替人看人听）")
    if bad:
        die(f"{bad} 项未通过")


# ---------------------------------------------------------------- 安装与新建
def fetch(url, dest):
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile() as tmp:
        with urllib.request.urlopen(url, timeout=60) as r:
            shutil.copyfileobj(r, tmp)
        tmp.flush()
        with tarfile.open(tmp.name) as t:
            t.extractall(dest, filter="data")


def cmd_setup(a):
    for name, kind in MODEL_URLS.items():
        if not (MODELS / name / "tokens.txt").exists():
            print(f"下载 {name} …")
            fetch(f"{REL}{kind}{name}.tar.bz2", MODELS)
    for name, ver in FONT_PKGS.items():
        if not (FONTS / name / "package/index.css").exists():
            print(f"下载字体 {name} …")
            fetch(f"https://registry.npmjs.org/@fontsource-variable/{name}/-/{name}-{ver}.tgz", FONTS / name)
    cmd_doctor(a)


def cmd_doctor(a):
    ok = True

    def row(name, good, fix):
        nonlocal ok
        ok &= bool(good)
        print(f"  {'✓' if good else '✗'} {name}{'' if good else '  → ' + fix}")

    row("Python ≥3.11.4", sys.version_info >= (3, 11, 4), "升级 Python")
    for b in ("ffmpeg", "ffprobe", "node"):
        row(b, shutil.which(b), f"安装 {b}")
    for m in ("numpy", "sherpa_onnx", "pypinyin", "rjieba"):
        row(m, subprocess.run([sys.executable, "-c", f"import {m}"], capture_output=True).returncode == 0,
            "pip install numpy sherpa-onnx pypinyin rjieba")
    if shutil.which("node"):
        r = subprocess.run(["node", str(SKILL / "scripts/render.cjs"), "check"], capture_output=True, text=True)
        row("Chromium（Playwright）", r.returncode == 0, "npm i -g playwright && npx playwright install chromium")
    for m in MODEL_URLS:
        row(f"模型 {m}", (MODELS / m / "tokens.txt").exists(), "koubo.py setup（共约 530 MB）")
    row("中文字体", all((FONTS / n / "package/index.css").exists() for n in FONT_PKGS), "koubo.py setup")
    if not ok:
        die("环境未就绪")
    print("环境就绪")


def cmd_init(a):
    if (a.dir / "project.json").exists():
        die(f"{a.dir} 已经是一个项目")
    for s in ("assets", "scenes", "sfx", "build", "output"):
        (a.dir / s).mkdir(parents=True, exist_ok=True)
    cfg = json.loads(json.dumps(DEFAULTS))
    cfg.update(title=a.title, aspect=a.aspect, theme=a.theme)
    save(a.dir / "project.json", cfg)
    if a.script:
        shutil.copy(a.script, a.dir / "script.txt")
    elif not (a.dir / "script.txt").exists():
        (a.dir / "script.txt").write_text("# 一行一句，空行分段。**重点词**会在字幕里高亮。\n# 读法和写法不同时：显示文本 || 读音文本\n", "utf-8")
    print("→", a.dir)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, help, d=True):
        s = sub.add_parser(name, help=help)
        s.set_defaults(fn=fn)
        if d:
            s.add_argument("dir", type=Path, help="项目目录")
        return s

    add("doctor", cmd_doctor, "检查环境", False)
    add("setup", cmd_setup, "下载离线模型和字体（一次）", False)
    s = add("init", cmd_init, "新建项目")
    s.add_argument("--title", default="")
    s.add_argument("--aspect", default="9:16", choices=list(SIZES))
    s.add_argument("--theme", default="night")
    s.add_argument("--script", help="已有口播稿")
    add("check-script", cmd_check_script, "稿件检查：时长、钩子、长句、风险词")
    s = add("audition", cmd_audition, "用第一句试听多个音色")
    s.add_argument("--voices", default="3,20,40,58,75,95")
    s = add("voice", cmd_voice, "配音并对齐到字；--audio 用自己的录音或口播视频")
    s.add_argument("--audio")
    s = add("lint", cmd_lint, "检查分镜")
    s.add_argument("--allow-missing", action="store_true")
    add("shotlist", cmd_shotlist, "导出待补素材与生成提示词")
    s = add("stills", cmd_stills, "出样图拼版并审计版面（渲染前给用户确认）")
    s.add_argument("--at", help="指定秒数，逗号分隔")
    s.add_argument("--allow-missing", action="store_true")
    s = add("preview", cmd_preview, "浏览器里带声音预览")
    s.add_argument("--port", type=int, default=4173)
    s.add_argument("--allow-missing", action="store_true")
    s = add("render", cmd_render, "渲染、混音、封面、字幕文件")
    s.add_argument("--draft", action="store_true", help="半分辨率快速出片")
    s.add_argument("--workers", type=int)
    s.add_argument("--cover", type=float, default=1.5, help="封面取第几秒")
    s.add_argument("--allow-missing", action="store_true")
    s = add("qa", cmd_qa, "成片质检")
    s.add_argument("--file")
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
