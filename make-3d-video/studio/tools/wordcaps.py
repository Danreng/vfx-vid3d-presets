#!/usr/bin/env python3
"""wordcaps.py — build TikTok-style word-block captions (1-3 words per block)
from edge-tts word timestamps, for the 3D Kaz studio's viral overlay.

Workflow:
  1. Generate the voice WITH word timestamps:
       edge-tts --voice es-MX-JorgeNeural --file script.txt \
                --write-media voice.mp3 --write-subtitles subs.vtt
     (edge-tts writes one cue per word into subs.vtt.)
  2. Mark keyword words in script.txt with *asterisks*:  aquí empieza la *trampa*
  3. Run this tool:
       python3 tools/wordcaps.py subs.vtt script.txt --out caps.js
     It prints a timing table and writes a `const CAPS = [...]` array in
     ABSOLUTE video seconds. Paste it into shots.js and pass it once:
       K.config({ wordCaps: CAPS });
     Blocks render white/uppercase with a black outline; *marked* words are
     wrapped in <span class="hl">…</span> and flash bright yellow (#FFD600).
     (Per-shot alternative: shot option caps: [{at, dur, html}] in shot seconds.)

Grouping rules: a block closes at --max-words words, at a pause longer than
--max-gap seconds, or after sentence punctuation (. ! ? ; :). Blocks shorter
than 0.28 s are held a little longer (never past the next block's start).
If the script and the subtitle words disagree, alignment is abandoned with a
warning and blocks are built from the subtitle text alone (no highlights).
"""
import argparse, json, re, sys

TS = re.compile(r'(?:(\d+):)?(\d+):(\d+)[.,](\d+)')


def parse_ts(s):
    m = TS.search(s)
    if not m:
        return None
    h, mi, se, ms = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + se + ms / (10 ** len(m.group(4)))


def read_cues(path):
    cues, cur = [], None
    for line in open(path, encoding='utf-8-sig'):
        line = line.strip()
        if '-->' in line:
            a, b = line.split('-->', 1)
            cur = {'start': parse_ts(a), 'end': parse_ts(b), 'text': ''}
            cues.append(cur)
        elif line and cur is not None and not line.startswith(('WEBVTT', 'NOTE')) and not line.isdigit():
            cur['text'] = (cur['text'] + ' ' + line).strip()
    return [c for c in cues if c['text']]


def norm(w):
    return re.sub(r'[^\wáéíóúñü]', '', w.lower().replace('*', ''))


def read_script(path):
    words = []
    for tok in open(path, encoding='utf-8').read().split():
        hl = '*' in tok
        words.append({'text': tok.replace('*', ''), 'hl': hl})
    return words


def main():
    ap = argparse.ArgumentParser(description='Word-block captions from edge-tts subtitles.')
    ap.add_argument('subs', help='subtitle file from edge-tts --write-subtitles (.vtt/.srt)')
    ap.add_argument('script', help='script text; wrap *keyword* words in asterisks to highlight them')
    ap.add_argument('--max-words', type=int, default=3)
    ap.add_argument('--max-gap', type=float, default=0.35, help='pause (s) that forces a new block')
    ap.add_argument('--out', default=None, help='write the CAPS array to this .js file')
    a = ap.parse_args()

    cues = read_cues(a.subs)
    script = read_script(a.script)
    cue_words = []
    for c in cues:
        for w in c['text'].split():
            cue_words.append({'start': c['start'], 'end': c['end'], 'text': w})

    words = cue_words
    if len(script) == len(cue_words) and all(norm(s['text']) == norm(c['text']) for s, c in zip(script, cue_words)):
        for s, c in zip(script, cue_words):
            c['text'], c['hl'] = s['text'], s['hl']
        print(f'aligned: {len(words)} words, {sum(1 for w in words if w.get("hl"))} highlighted', file=sys.stderr)
    else:
        print(f'WARNING: script ({len(script)} words) does not match subtitles ({len(cue_words)} words); '
              'building blocks from the subtitle text without highlights.', file=sys.stderr)
        for c in cue_words:
            c['hl'] = False

    blocks, cur = [], []
    for w in words:
        if cur:
            gap = w['start'] - cur[-1]['end']
            prev_end = cur[-1]['text'].rstrip('*"').endswith(('.', '!', '?', ';', ':'))
            if len(cur) >= a.max_words or gap > a.max_gap or prev_end:
                blocks.append(cur); cur = []
        cur.append(w)
    if cur:
        blocks.append(cur)

    out = []
    for i, b in enumerate(blocks):
        start, end = b[0]['start'], b[-1]['end']
        nxt = blocks[i + 1][0]['start'] if i + 1 < len(blocks) else end + 1
        end = min(max(end, start + 0.28), nxt) if end - start < 0.28 else end
        html = ' '.join(f'<span class="hl">{w["text"]}</span>' if w.get('hl') else w['text'] for w in b)
        out.append({'start': round(start, 3), 'end': round(end, 3), 'html': html})
        print(f'{start:7.2f} -> {end:7.2f}  {re.sub("<[^>]+>", "*", html)}')

    js = 'const CAPS = ' + json.dumps(out, ensure_ascii=False) + ';\n'
    if a.out:
        open(a.out, 'w', encoding='utf-8').write('// Word-block captions from tools/wordcaps.py — pass via K.config({ wordCaps: CAPS })\n' + js)
        print(f'wrote {len(out)} blocks to {a.out}', file=sys.stderr)
    else:
        print(js)


if __name__ == '__main__':
    main()
