#!/usr/bin/env python3
"""Sound, subtitles and chapters of the review film. numpy and ffmpeg.

    python mux.py times SAY.json TAKES OUT/voice.json            lengths of the sentences, for data.mjs
    python mux.py film  SAY.json TAKES FILM.json PICTURE.mp4 OUT.mp4

TAKES: the folder that voice.py wrote. FILM.json: window.FILM of the page (film.mjs). The film gets chapters and a subtitle track that one can
switch on; the same subtitles are written next to it as .srt."""
import glob
import json
import os
import subprocess
import sys

import numpy as np

SR, TEMPO = 48000, 1.12           # the synthetic voice speaks a little slowly: 12 % faster, same pitch


def takes(say, folder):
    by = {}
    for f in sorted(glob.glob(os.path.join(folder, "voice-*.json"))):
        for q in json.load(open(f)).values():
            if q["text"] not in by or q["ok"]:
                by[q["text"]] = q
    miss = [k for k, t in say.items() if t not in by]
    if miss:
        print("no voice for", len(miss), "sentences:", *miss[:12])
    return {k: by[t] for k, t in say.items() if t in by}


def stamp(t):
    h, m = divmod(int(t), 3600)
    m, s = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{int(round((t % 1) * 1000)) % 1000:03d}"


def lines(text, most=46):
    """one or two lines of a subtitle, cut near the middle"""
    if len(text) <= most:
        return text
    w, best = text.split(" "), None
    for i in range(1, len(w)):
        a, b = " ".join(w[:i]), " ".join(w[i:])
        c = max(len(a), len(b)) - (4 if a[-1] in ",.:;" else 0)
        if best is None or c < best[0]:
            best = (c, a + "\n" + b)
    return best[1]


def pieces(text, most=92):
    """a long sentence in several subtitles, cut at a comma or a full stop"""
    if len(text) <= most:
        return [text]
    best = None
    for i, ch in enumerate(text[:-1]):
        if text[i + 1] == " " and i > 12 and len(text) - i > 12:
            c = abs(i - len(text) / 2) - (30 if ch in ".:" else 20 if ch in ",;" else 0)
            if text[i + 2:i + 3] in "!?:;%°€" or text[i - 1:i + 1].strip().isdigit():
                c += 60
            if best is None or c < best[0]:
                best = (c, i + 1)
    i = best[1]
    return pieces(text[:i].strip(), most) + pieces(text[i:].strip(), most)


def main():
    mode, say, folder = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
    T = takes(say, folder)
    if mode == "times":
        json.dump({k: {"d": round(q["d"] / TEMPO + 0.04, 3)} for k, q in T.items()}, open(sys.argv[4], "w"))
        bad = [k for k, q in T.items() if not q["ok"]]
        print(len(T), "sentences,", round(sum(q["d"] for q in T.values()) / TEMPO), "s;", len(bad), "to listen to:", *bad)
        return
    film, picture, out = json.load(open(sys.argv[4])), sys.argv[5], sys.argv[6]
    track, srt = np.zeros(int((film["total"] + 1) * SR), "f4"), []
    for s in film["list"]:
        for i, a in enumerate(s["at"]):
            q = T.get(f"{s['id']}.{i}")
            if not q:
                continue
            raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(folder, q["file"]), "-af", f"atempo={TEMPO},afade=t=in:d=0.01", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
            y = np.frombuffer(raw, "f4").copy()
            n = min(960, len(y))
            y[-n:] *= np.linspace(1, 0, n)
            loud = np.sqrt(np.mean(y[np.abs(y) > 0.01] ** 2)) if (np.abs(y) > 0.01).any() else 1
            p = int((s["t0"] + a) * SR)
            track[p:p + len(y)] += y * 0.09 / loud                             # the same level for every sentence
            text, t0, t1 = s["say"][i]["t"], s["t0"] + a, s["t0"] + s["en"][i]
            L = pieces(text)
            t = t0
            for k, piece in enumerate(L):
                d = (t1 - t0) * len(piece) / sum(map(len, L))
                srt.append((t, t + d - (0.04 if k < len(L) - 1 else -0.2), lines(piece)))
                t += d
    base = os.path.splitext(out)[0]
    wav, meta, sub = base + ".wav.tmp", base + ".meta.tmp", base + ".srt"
    track.tofile(wav)
    open(sub, "w").write("\n".join(f"{i + 1}\n{stamp(a)} --> {stamp(b)}\n{t}\n" for i, (a, b, t) in enumerate(srt)))
    m = [";FFMETADATA1", "title=Polar Base Light : revue de conception", "comment=Base calculée, jamais construite. Voix de synthèse.", "language=fra"]
    for c in film["chapters"]:
        L = [s for s in film["list"] if s["ch"] == c["n"]]
        if L:
            m += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(L[0]['t0'] * 1000)}", f"END={int((L[-1]['t0'] + L[-1]['T']) * 1000)}", f"title={c['t']}"]
    open(meta, "w").write("\n".join(m))
    ff = ["ffmpeg", "-y", "-loglevel", "error"]
    af = "highpass=f=60,acompressor=threshold=-20dB:ratio=2:attack=8:release=160,loudnorm=I=-16:TP=-1.5:LRA=9"
    src = ["-i", picture, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", wav, "-i", sub, "-i", meta, "-map", "0:v", "-map", "1:a", "-map", "2:s", "-map_metadata", "3", "-map_chapters", "3"]
    tail = ["-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-c:s", "mov_text", "-metadata:s:s:0", "language=fra", "-metadata:s:a:0", "language=fra", "-movflags", "+faststart", "-shortest"]
    subprocess.run(ff + src + ["-c:v", "copy", "-af", af] + tail + [out], check=True)
    os.unlink(wav), os.unlink(meta)
    print(out, f"{film['total']:.1f} s, {len(srt)} subtitles")


main()
