#!/usr/bin/env python3
"""timing.py voice.mp3 script.txt [--out work] [--noise -35] [--min-silence 0.18] [--fps 30]

Aligns script phrases to the voiceover without speech recognition:
  1. reads the voice duration (ffprobe),
  2. finds speech segments by silence detection (ffmpeg silencedetect),
  3. splits the script into phrases at punctuation,
  4. spreads the phrases over the speech time in proportion to their syllables,
  5. snaps sentence ends to the nearest real pause.
Accuracy is about +/-0.3 s, enough because the final nudge happens in the editor.
Writes <out>/phrases.json and prints a table. Check that pauses fall at sentence ends.
"""
import argparse, json, math, os, re, subprocess, sys

VOWELS = "aeiouyáéíóúüàèìòùâêîôûäëïöå"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", path])
    try:
        return float(r.stdout.strip())
    except ValueError:
        sys.exit("could not read the duration of %s: %s" % (path, r.stderr.strip()))


def speech_segments(path, total, noise_db, min_sil):
    r = run(["ffmpeg", "-nostats", "-i", path, "-af",
             "silencedetect=noise=%sdB:d=%s" % (noise_db, min_sil), "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    sil = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else total
        sil.append((max(0.0, s), min(total, e)))
    segs, cur = [], 0.0
    for s, e in sil:
        if s - cur > 0.05:
            segs.append((cur, s))
        cur = e
    if total - cur > 0.05:
        segs.append((cur, total))
    return segs


def syllables(word):
    groups = re.findall("[%s]+" % VOWELS, word.lower())
    return max(1, len(groups))


def split_phrases(text):
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.findall(r"[^.,;:!?…—]+[.,;:!?…—]*", text)
    out = []
    for p in parts:
        p = p.strip()
        if not re.search(r"\w", p):
            if out:
                out[-1] += p
            continue
        out.append(p)
    return out


def to_real(t_speech, segs):
    acc = 0.0
    for s, e in segs:
        d = e - s
        if t_speech <= acc + d + 1e-9:
            return s + (t_speech - acc)
        acc += d
    return segs[-1][1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("voice")
    ap.add_argument("script")
    ap.add_argument("--out", default="work")
    ap.add_argument("--noise", default="-35")
    ap.add_argument("--min-silence", default="0.18")
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()

    total = duration(a.voice)
    segs = speech_segments(a.voice, total, a.noise, a.min_silence)
    if not segs:
        sys.exit("no speech found; try a higher --noise value such as -30")
    phrases = split_phrases(open(a.script, encoding="utf-8").read())
    if not phrases:
        sys.exit("the script has no words")

    syl = [sum(syllables(w) for w in re.findall(r"[\w'’-]+", p)) for p in phrases]
    n_syl = float(sum(syl))
    speech_total = sum(e - s for s, e in segs)

    # boundaries between phrases, in real time
    bounds, cum = [], 0
    for k in range(len(phrases) - 1):
        cum += syl[k]
        bounds.append(to_real(cum / n_syl * speech_total, segs))

    # snap sentence ends to the nearest real pause (gap midpoint)
    gaps = [((segs[i][1] + segs[i + 1][0]) / 2, segs[i][1], segs[i + 1][0])
            for i in range(len(segs) - 1)]
    cuts = []  # (end_of_phrase_k, start_of_phrase_k+1)
    used = set()
    for k, b in enumerate(bounds):
        end_t = start_t = b
        if re.search(r"[.!?…]$", phrases[k]):
            best, bd = None, 0.5
            for gi, (mid, gs, ge) in enumerate(gaps):
                if gi in used:
                    continue
                if abs(mid - b) < bd:
                    best, bd = gi, abs(mid - b)
            if best is not None:
                used.add(best)
                end_t, start_t = gaps[best][1], gaps[best][2]
        cuts.append((end_t, start_t))

    out = []
    for k, p in enumerate(phrases):
        start = segs[0][0] if k == 0 else cuts[k - 1][1]
        end = segs[-1][1] if k == len(phrases) - 1 else cuts[k][0]
        words = len(re.findall(r"[\w'’-]+", p))
        out.append({"i": k + 1, "text": p, "start": round(start, 2), "end": round(end, 2),
                    "words": words, "sentence_end": bool(re.search(r"[.!?…]$", p))})
    # contiguous beat windows: each phrase's window runs to the next phrase's start
    for k, ph in enumerate(out):
        ph["window_start"] = 0.0 if k == 0 else out[k]["start"]
        ph["window_end"] = total if k == len(out) - 1 else out[k + 1]["start"]
        ph["window_start"] = round(ph["window_start"], 2)
        ph["window_end"] = round(ph["window_end"], 2)

    os.makedirs(a.out, exist_ok=True)
    res = {"voice": a.voice, "duration": round(total, 3),
           "frames": int(round(total * a.fps)), "fps": a.fps,
           "speech_segments": [[round(s, 2), round(e, 2)] for s, e in segs],
           "phrases": out}
    with open(os.path.join(a.out, "phrases.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)

    print("duration %.2f s  |  frames %d at %d fps  |  speech segments %d  |  phrases %d"
          % (total, res["frames"], a.fps, len(segs), len(out)))
    print("%-3s %-13s %-5s %s" % ("#", "window (s)", "words", "text"))
    for ph in out:
        print("%-3d %5.2f-%-6.2f %-5d %s" % (ph["i"], ph["window_start"], ph["window_end"],
                                            ph["words"], ph["text"]))
    print("Check: pauses should fall at sentence ends. Wrote %s" % os.path.join(a.out, "phrases.json"))


if __name__ == "__main__":
    main()
