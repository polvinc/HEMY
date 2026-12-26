#!/usr/bin/env python3
"""The voice of the review film, on a computer with an Nvidia card: python voice.py SAY.json VOICE.safetensors OUT_DIR

SAY.json: {"scene.0": "sentence", ...}. Kyutai TTS 1.6B (CC-BY 4.0) reads each sentence several times with one French voice of kyutai/tts-voices.
Whisper listens to every reading: the reading that is kept has every word, no silence in the middle of a group of words, a pause at every comma
and full stop, and a normal speed. A pause that is too short is then made longer (PAUSE). The words and their times go to OUT_DIR/voice.json with
one wav for each sentence. A sentence that is already good is not read again.
MODELS: folder with the files of kyutai/tts-1.6b-en_fr. TAKES: readings of each sentence (3)."""
import difflib
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf
import torch
from moshi.models.loaders import CheckpointInfo
from moshi.models.tts import TTSModel
from num2words import num2words
from transformers import pipeline

say, voice, out, M, TAKES = json.load(open(sys.argv[1])), Path(sys.argv[2]), sys.argv[3], os.environ["MODELS"], int(os.environ.get("TAKES", 3))
os.makedirs(out, exist_ok=True)
book = os.path.join(out, "voice.json")
old = {q["text"]: q for q in json.load(open(book)).values() if q["ok"] and q["voice"] == voice.name} if os.path.exists(book) else {}


def norm(t):
    """words without accents, figures and units in full, so that two spellings of the same sound are equal"""
    w = lambda n: num2words(int(n), lang="fr")
    t = t.lower().replace("’", "'").replace("\u202f", " ").replace("\u00a0", " ")
    t = re.sub(r"(?<=\d)[ .](?=\d{3}\b)", "", t)
    t = re.sub(r"\b6061\b", "soixante soixante et un", t)
    t = re.sub(r"\b(?:aime|èmme|me|emme|m)[ .-]*(?=5\b|6\b|six|cinq|a?\d)", "m ", t)
    t = re.sub(r"(\d+)[,.](\d+) ?kg", lambda m: f"{w(m[1])} kilos " + ("et demi" if m[2] == "5" else w(m[2])), t)
    t = re.sub(r"(\d+)[,.](\d+) ?mm", lambda m: f"{w(m[1])} millimetres " + w(m[2]), t)
    t = re.sub(r"(\d+)[,.](\d+)", lambda m: f"{w(m[1])} virgule {w(m[2])}", t)
    t = re.sub(r"n(?:ew|eu|iou|u)ton+e?(s?)\b", r"newton\1", t)
    for a, b in ((r"\bn[.·]?m\b", "newton metre"), (r"new?ton[- ]?m[eè]tres?", "newton metre"), (r"new?tom[eè]tres?", "newton metre"), (r"\bmpa\b", "megapascals"), (r"\bkg\b", "kilos"), (r"\bkm[ /]?h\b", "kilometres a l heure"), (r"\bmm\b", "millimetres"), (r"\bcm\b", "centimetres"), (r"(?<=\d) ?n\b", " newtons"), (r"°c?", " degres"), (r"%", " pour cent"), (r"€", " euros"), (r"\b1er\b", "premier")):
        t = re.sub(a, b, t)
    t = re.sub(r"\d+", lambda m: " " + w(m[0]) + " ", t)
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    L = re.findall(r"[a-z]+", t)
    return [re.sub(r"(?<=\w\w\w)(?:es|s|e|ent|x|ees|ee|er|ez)$", "", {"une": "un", "azimuth": "azimut", "sert": "serre", "sers": "serre", "flechi": "flechit"}.get(x, x)) for x in L]


info = CheckpointInfo.from_hf_repo("local", moshi_weights=f"{M}/dsm_tts_1e68beda@240.safetensors", mimi_weights=f"{M}/tokenizer-e351c8d8-checkpoint125.safetensors", tokenizer=f"{M}/tokenizer_spm_8k_en_fr_audio.model", config_path=f"{M}/config.json")
tts = TTSModel.from_checkpoint_info(info, n_q=32, temp=0.6, device="cuda")
SR, STEP = tts.mimi.sample_rate, tts.mimi.frame_size
asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", device="cuda", torch_dtype=torch.float16)


# after each sign: pause asked from the voice, shortest and longest pause that is left in the sound, in seconds
PAUSE = {",": (.12, .24, .42), ";": (.24, .42, .60), ":": (.24, .42, .60), ".": (.32, .60, .80), "?": (.32, .65, .85), "!": (.32, .60, .80)}


def tokens(t):
    """words with their sign: 'les pointes :' gives 'pointes:'"""
    return re.sub(r"\s+([:;?!])", r"\1", t).split()


def script(t):
    L = tokens(t)
    return " ".join(re.sub(r"[:;]$", ",", w) + (f' <break time="{PAUSE[w[-1]][0]:.2f}s"/>' if w[-1] in PAUSE and i < len(L) - 1 else "") for i, w in enumerate(L))


def silences(y):
    """[(start, length)] of the quiet parts, seconds"""
    e = librosa.feature.rms(y=y, frame_length=1024, hop_length=120)[0]
    R, n = [], 0
    for i, z in enumerate([*(e < .03 * e.max()), False]):
        if z:
            n += 1
        elif n:
            R.append(((i - n) * 120 / SR, n * 120 / SR))
            n = 0
    return R


def breathe(y, words):
    """every pause within its limits: silence added or taken away in the middle of the quiet part. Gives also the pauses as they were read"""
    Q, cuts, was = silences(y), [], []
    for (w, t), (_, u) in zip(words, words[1:]):
        if w[-1] not in PAUSE:
            continue
        q = max([(min(a + n, u + .3) - max(a, t), a, n) for a, n in Q if a < u + .3 and a + n > t + .05], default=(0, 0, 0))
        was.append((w, round(q[2], 2)))
        if q[2] > .03 and (not cuts or q[1] + q[2] / 2 > cuts[-1][0] + .1):           # one quiet part serves one sign only
            cuts.append((q[1] + q[2] / 2, min(max(q[2], PAUSE[w[-1]][1]), PAUSE[w[-1]][2]) - q[2]))
    out, last, W, F = [], 0, [list(w) for w in words], int(.004 * SR)
    for at, more in cuts:
        n = int(at * SR)
        a = y[last:n if more >= 0 else n + int(more * SR / 2)].copy()
        a[-F:] *= np.linspace(1, 0, F)[-len(a):]
        out += [a, np.zeros(max(0, int(more * SR)), y.dtype)]
        last = n if more >= 0 else n - int(more * SR / 2)
        for q, (_, t) in zip(W, words):
            q[1] = round(q[1] + (more if t > at - .12 else 0), 3)
    return np.concatenate(out + [y[last:]]), [tuple(w) for w in W], was


def read(texts, seed):
    """[(sound, [(word, start)])]"""
    torch.manual_seed(seed)
    cond, pcm = tts.make_condition_attributes([voice], cfg_coef=2.0), [[] for _ in texts]
    with torch.no_grad():
        res = tts.generate([tts.prepare_script([script(t)], padding_between=1) for t in texts], [cond] * len(texts))
        fr = torch.cat(res.frames, -1)
        with tts.mimi.streaming(len(texts)):
            for t in range(tts.delay_steps, fr.shape[-1]):
                x = tts.mimi.decode(fr[:, 1:, t:t + 1].clamp(min=0)).cpu().numpy()
                for i in range(len(texts)):
                    pcm[i].append(x[i, 0])
    out = []
    for i in range(len(texts)):
        y, end = np.clip(np.concatenate(pcm[i]), -1, 1), res.end_steps[i]
        y = y[: int((end + tts.final_padding) * STEP)] if end is not None else y
        e = librosa.feature.rms(y=y, frame_length=1024, hop_length=240)[0]
        k = np.flatnonzero(e > .02 * e.max())
        a, b = max(0, k[0] * 240 - int(.04 * SR)), min(len(y), k[-1] * 240 + int(.12 * SR))
        T = [n for w, n in res.all_transcripts[i] if w]
        W = tokens(texts[i])
        assert len(T) == len(W), (len(T), len(W), texts[i])
        out.append((y[a:b], [(w, round(n * STEP / SR - a / SR, 3)) for w, n in zip(W, T)]))
    return out


def ending(text, z):
    """how clearly the voice says "newtonne" and not "newton" with a nasal vowel, for each time the word comes: about -4 when right, -12 when wrong"""
    n = len(re.findall(r"newtonne", text))
    if not n:
        return 0
    feat = asr.feature_extractor(z, sampling_rate=16000, return_tensors="pt").input_features.to("cuda", torch.float16)
    pre, L = asr.tokenizer.convert_tokens_to_ids(["<|startoftranscript|>", "<|fr|>", "<|transcribe|>", "<|notimestamps|>"]), []
    for t in (text.replace("newtonne", "neutonne"), text.replace("newtonne", "neuton")):
        ids = torch.tensor([pre + asr.tokenizer.encode(t, add_special_tokens=False)], device="cuda")
        with torch.no_grad():
            p = asr.model(input_features=feat, decoder_input_ids=ids).logits[0].float().log_softmax(-1)
        L.append(sum(p[i - 1, ids[0, i]].item() for i in range(len(pre), ids.shape[1])))
    return round((L[0] - L[1]) / n, 2)


def judge(text, y, words, q):
    A, B = norm(text), norm(q["text"])
    bad = [(" ".join(A[a:b]), " ".join(B[c:d])) for o, a, b, c, d in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if o != "equal" and "".join(A[a:b]) != "".join(B[c:d])]
    miss = sum(max(len(a.split()), len(b.split())) for a, b in bad)
    runs = silences(y)
    # a silence is allowed after a comma or a full stop only: "quatre virgule ... six mètres" hurts the ear
    inside = [(round(g, 2), w) for t, g in runs if g > .2 for w in [([w for w, s in words if s <= t + .05] or [""])[-1]] if not re.search(r"[.,;:!?]$", w)]
    y2, words2, was = breathe(y, words)
    return y2, dict(heard=q["text"].strip(), bad=bad, gap=round(max([g for _, g in runs] or [0]), 2), inside=inside, swallowed=[w for w, g in was if g < (.05 if w[-1] == "," else .12)], pauses=was, d=round(len(y2) / SR, 3), rate=round(len(y) / SR / len(text), 4), words=words2, miss=miss, ending=ending(text, librosa.resample(y, orig_sr=SR, target_sr=16000)))


def score(q, rate):
    return round(q["miss"] + .5 * max(0, -5.5 - q["ending"]) + sum(4 * (g - .2) for g, _ in q["inside"]) + .4 * len(q["swallowed"]) + 60 * max(0, abs(q["rate"] - rate) - .008), 3)


t0 = time.time()
res = {k: old[t] for k, t in say.items() if t in old}
todo = sorted([k for k in say if k not in res], key=lambda k: len(say[k]))
best, rate = {}, None
for n in range(TAKES):
    L = [k for k in todo if n < 2 or best[k][1]["score"] > .3]
    for b in range(0, len(L), 24):
        K = L[b:b + 24]
        R = read([say[k] for k in K], 1000 * n + b + 1)
        H = asr([{"raw": librosa.resample(y, orig_sr=SR, target_sr=16000), "sampling_rate": 16000} for y, _ in R], batch_size=6, generate_kwargs={"language": "french", "task": "transcribe"})
        Q = [judge(say[k], y, w, h) for k, (y, w), h in zip(K, R, H)]
        rate = rate or float(np.median([q["rate"] for _, q in Q]))
        for k, (y, q) in zip(K, Q):
            q["score"] = score(q, rate)
            if k not in best or q["score"] < best[k][1]["score"]:
                best[k] = (y, q)
        torch.cuda.empty_cache()
        print(f"  {n + 1}.{b}: {time.time() - t0:.0f} s", flush=True)
    print(f"reading {n + 1}: {len(L)} sentences, {sum(best[k][1]['score'] > .3 for k in todo)} not good yet, {time.time() - t0:.0f} s", flush=True)
for k, (y, q) in best.items():
    f = f"{k}_{hashlib.md5((voice.name + say[k]).encode()).hexdigest()[:8]}.wav"
    sf.write(os.path.join(out, f), y, SR)
    res[k] = dict(text=say[k], voice=voice.name, file=f, ok=q["score"] <= 1.5, **q)
json.dump({k: res[k] for k in say}, open(book, "w"), ensure_ascii=False, indent=1)
for k in say:
    if res[k]["score"] > .3:
        print("LISTEN" if not res[k]["ok"] else "small ", k, res[k]["score"], res[k]["bad"], "gap", res[k]["gap"], res[k]["inside"], "no pause", res[k]["swallowed"], "newtonne", res[k].get("ending", 0), "rate", res[k]["rate"])
print(f"{len(say)} sentences, {sum(res[k]['d'] for k in say):.0f} s of speech, {sum(not res[k]['ok'] for k in say)} to listen to, {time.time() - t0:.0f} s")
