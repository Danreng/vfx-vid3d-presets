#!/usr/bin/env python3
"""mix.py voice [--music FILE] [--sfx FILE] [--music-stop SEC] [--out mix.wav]

Mixes the untouched voice with a music stem and an SFX stem.
  * music -> exactly 50 % of the voice's gated RMS (-6.02 dB)
  * SFX   -> 50 % of the voice's gated RMS, peaks capped at 0.7x the voice peak
  * no ducking, no compression; the voice stays at gain 1.
Inputs can be any audio or video file (the audio track is used). --sfx is the SFX stem (clean clip audio, a library or a synthesized stem); never pass clip audio that contains voices.
Output is a 32-bit float stereo WAV at 48 kHz (no clipping); finish.sh applies the single
linear gain and the peak limiter. The result is as long as the voice.
"""
import argparse, subprocess, sys
import numpy as np

SR = 48000
TARGET = 0.5  # linear, -6.02 dB


def load(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "2", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True)
    if r.returncode != 0:
        sys.exit("ffmpeg could not read %s: %s" % (path, r.stderr.decode(errors="ignore")[:200]))
    a = np.frombuffer(r.stdout, dtype="<f4")
    if a.size < 2:
        return np.zeros((0, 2), dtype=np.float32)
    return a[: (a.size // 2) * 2].reshape(-1, 2).astype(np.float32)


def gated_rms(a, win=0.05, gate_db=25.0):
    """RMS over the 50 ms windows that are within gate_db of the loudest window."""
    m = a.mean(axis=1)
    n = int(SR * win)
    k = len(m) // n
    if k == 0:
        return 0.0
    e = (m[: k * n].reshape(k, n) ** 2).mean(axis=1)
    top = e.max()
    if top <= 0:
        return 0.0
    keep = e > top * 10 ** (-gate_db / 10)
    return float(np.sqrt(e[keep].mean()))


def db(x):
    return 20 * np.log10(max(x, 1e-12))


def fit(a, n, loop=False):
    if len(a) == 0:
        return np.zeros((n, 2), dtype=np.float32)
    if len(a) < n and loop:
        a = np.tile(a, (int(np.ceil(n / len(a))), 1))
    if len(a) >= n:
        return a[:n]
    out = np.zeros((n, 2), dtype=np.float32)
    out[: len(a)] = a
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("voice")
    ap.add_argument("--music")
    ap.add_argument("--sfx")
    ap.add_argument("--music-stop", type=float, default=None,
                    help="cut the music at this time in seconds (the twist line)")
    ap.add_argument("--out", default="mix.wav")
    a = ap.parse_args()

    v = load(a.voice)
    if len(v) == 0:
        sys.exit("the voice file has no audio")
    n = len(v)
    rv = gated_rms(v)
    pv = float(np.abs(v).max())
    mix = v.copy()
    print("voice : gated RMS %.1f dBFS, peak %.1f dBFS, %.2f s" % (db(rv), db(pv), n / SR))

    if a.music:
        m = load(a.music)
        if len(m) == 0:
            print("music : no audio found in %s, skipped" % a.music)
        else:
            if len(m) < n:
                print("music : shorter than the voice, looped")
            rm = gated_rms(m)
            gm = TARGET * rv / rm if rm > 0 else 0.0
            m = fit(m, n, loop=True) * gm
            if a.music_stop is not None:
                s = int(a.music_stop * SR)
                fade = int(0.15 * SR)
                if 0 < s < n:
                    f0 = max(0, s - fade)
                    m[f0:s] *= np.linspace(1, 0, s - f0)[:, None]
                    m[s:] = 0
            mix += m
            print("music : %.2f dB vs voice (target -6.02), gain %.3f" % (db(rm * gm) - db(rv), gm))

    if a.sfx:
        s_ = load(a.sfx)
        if len(s_) == 0:
            print("sfx   : no audio found in %s, skipped" % a.sfx)
        else:
            rs = gated_rms(s_)
            ps = float(np.abs(s_).max())
            gs = TARGET * rv / rs if rs > 0 else 0.0
            capped = False
            if ps * gs > 0.7 * pv:
                gs = 0.7 * pv / ps
                capped = True
            s_ = fit(s_, n) * gs
            mix += s_
            print("sfx   : %.2f dB vs voice (target -6.02 or lower)%s, peak %.2fx the voice peak (cap 0.70), gain %.3f"
                  % (db(rs * gs) - db(rv), " [peak-capped]" if capped else "",
                     float(np.abs(s_).max()) / pv, gs))

    print("mix   : peak %.1f dBFS (finish.sh applies the single linear gain and the limiter)" % db(float(np.abs(mix).max())))
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2",
                        "-i", "-", "-c:a", "pcm_f32le", a.out], input=mix.astype("<f4").tobytes())
    if r.returncode != 0:
        sys.exit("could not write %s" % a.out)
    print("wrote %s" % a.out)


if __name__ == "__main__":
    main()
