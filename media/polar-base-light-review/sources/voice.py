#!/usr/bin/env python3
"""The voice of the review film, on a computer with an Nvidia card: python voice.py SAY.json REFERENCE.wav OUTDIR [K N]

SAY.json: {"scene.0": "sentence", ...}. Chatterbox (Resemble AI, MIT) reads each sentence with the timbre of the reference, here the synthetic
voice "tom" of Piper, no real person of the project. Whisper listens to it, and the sentence is read again if a word is missing or changed.
Writes one wav for each sentence, and OUTDIR/voice-K.json. A sentence that is already good is not read again. K N: only the part K of N, to run
several at the same time.
Uses the comparison of narration.py, next to it in ~/voix (written by the author for another film)."""
import glob
import hashlib
import json
import os
import re
import sys
import time

import librosa
import numpy as np
import soundfile as sf
import torch
from num2words import num2words

sys.path.insert(0, os.path.expanduser("~/voix"))
from narration import ecarts

say, ref, out = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
K, N = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
os.makedirs(out, exist_ok=True)
book = os.path.join(out, f"voice-{os.path.splitext(os.path.basename(sys.argv[1]))[0]}-{K}.json")
old = [q for f in glob.glob(os.path.join(out, "voice-*.json")) for q in json.load(open(f)).values()]


def plain(t):
    """what Whisper wrote, with its numbers and units in words, as speak.js writes them"""
    w = lambda n: num2words(int(n), lang="fr")
    t = re.sub(r"(?<=\d)[ \u202f\u00a0.](?=\d{3}\b)", "", t)
    t = re.sub(r"2768", "vingt-sept soixante-huit", re.sub(r"6061|60[ -]?61", "soixante soixante et un", t))
    t = re.sub(r"(\d+),(\d+)", lambda m: f"{w(m[1])} virgule " + "zéro " * (len(m[2]) - len(m[2].lstrip("0"))) + (w(m[2]) if int(m[2]) else ""), t)
    t = re.sub(r"\b[aA][zs]i(?:mu(?:th?|te|the)?s?|mou)\b", "azimute", t)                     # spelling of Whisper, same sound
    t = re.sub(r"\bvi[sc]e?s?\b", "visse", t)
    t = re.sub(r"\bN[.,·]? ?m(?:ettre|ètre|etre)?s?\b", "newton mètre", t)
    t = re.sub(r"\bk(?:m|ilomètres?)[ /]?(?:h\b|heures?)", "kilomètres heure", t)
    for a, b in ((r"N[.·]m\b|newtons?[- ]mètres?", "newton mètre"), (r"MPa\b", "mégapascals"), (r"\bkg\b", "kilogrammes"), (r"km/h", "kilomètres heure"), (r"\bmm\b", "millimètres"), (r"\bcm\b", "centimètres"), (r"(?<= )m(?= )", "mètres"),
                 (r"(?<=\d )N\b", "newtons"), (r"°", " degrés"), (r"%", " pour cent"), (r"€", " euros"), (r"\bPTFE\b", "P T F E"), (r"\bm²", "mètres carrés"), (r"\+/-|±", "plus ou moins")):
        t = re.sub(a, b, t)
    return t


from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from transformers import pipeline

tts = ChatterboxMultilingualTTS.from_pretrained(device="cuda")
tts.prepare_conditionals(ref, exaggeration=0.4)
asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", device="cuda", torch_dtype=torch.float16)
by_text = {q["text"]: q for q in old if q.get("ok")}


def parts(t, short=70, most=230):
    """a long text, sentence by sentence: the voice stays steady. A very short sentence stays with its neighbour"""
    L = []
    for p in re.split(r"(?<=[.!?]) +", t):
        if L and (len(L[-1]) < short or len(p) < short) and len(L[-1]) + len(p) < most:
            L[-1] += " " + p
        else:
            L.append(p)
    return L


def read(text, seed):
    """the best of six readings: every word heard, normal speed, no long silence"""
    best = None
    for k in range(6):
        torch.manual_seed(seed + k)
        y = tts.generate(text, language_id="fr", exaggeration=0.4, cfg_weight=0.5, temperature=0.65).squeeze(0).cpu().numpy().astype(np.float32)
        y, _ = librosa.effects.trim(y, top_db=38)
        d = len(y) / tts.sr
        if d > 29:                                            # the voice got lost
            continue
        heard = asr({"raw": librosa.resample(y, orig_sr=tts.sr, target_sr=16000), "sampling_rate": 16000}, generate_kwargs={"language": "french", "task": "transcribe"})["text"].strip()
        bad, small = ecarts(plain(text), plain(heard))
        rate = d / max(len(text), 1)
        e = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0]
        quiet, run, longest = e < 0.012 * max(e.max(), 1e-6) / 0.3, 0, 0
        for q in quiet:
            run = run + 1 if q else 0
            longest = max(longest, run)
        gap = longest * 256 / tts.sr
        score = (len(bad) + (not 0.043 <= rate <= 0.100) + (gap > 0.95), len(small), abs(rate - 0.066))
        if best is None or score < best[0]:
            best = (score, y, dict(heard=heard, bad=bad, gap=round(gap, 2), take=k + 1, ok=bool(score[0] == 0 and score[1] <= 1)))
        if best[2]["ok"]:
            break
    if best is None:
        raise SystemExit("no reading below 30 s: " + text)
    return best[1], best[2]


res, t0 = {}, time.time()
for n, (key, text) in list(enumerate(say.items()))[K::N]:
    if text in by_text and os.path.exists(os.path.join(out, by_text[text]["file"])):
        res[key] = by_text[text]
        continue
    ys, qs = [], []
    for j, part in enumerate(parts(text)):
        y, q = read(part, 97 * n + 1009 * j)
        ys += [np.zeros(int(0.30 * tts.sr), "f4"), y] if ys else [y]
        qs.append(q)
    y, ok = np.concatenate(ys), all(q["ok"] for q in qs)
    q = dict(text=text, d=round(len(y) / tts.sr, 3), ok=ok, take=max(q["take"] for q in qs), heard=" | ".join(q["heard"] for q in qs), bad=[b for q in qs for b in q["bad"]], gap=max(q["gap"] for q in qs))
    q["file"] = f"{key}_{hashlib.md5(text.encode()).hexdigest()[:8]}.wav"
    sf.write(os.path.join(out, q["file"]), y, tts.sr)
    res[key] = q
    print(("ok   " if ok else "CHECK"), key, f"{q['d']:.1f} s, {len(qs)} parts, take {q['take']}", "" if ok else f"| {text} | heard: {q['heard']} | {q['bad']} gap {q['gap']}", flush=True)
    json.dump(res, open(book, "w"), ensure_ascii=False, indent=1)
json.dump(res, open(book, "w"), ensure_ascii=False, indent=1)
print(f"{len(res)} sentences, {sum(q['d'] for q in res.values()):.0f} s of speech, {sum(not q['ok'] for q in res.values())} to check, {time.time() - t0:.0f} s")
