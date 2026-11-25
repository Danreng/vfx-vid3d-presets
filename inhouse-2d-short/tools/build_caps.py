#!/usr/bin/env python3
"""Build viral word-block captions (CAPS array) for the in-house 2D engine.

Usage:
  build_caps.py phrases.json guion-marcado.txt [out.js]

Inputs:
  phrases.json  - output of the cartoon skill's timing.py: {"phrases": [{text, start, end}, ...]}
  guion-marcado - one line per phrase, same order; keyword words wrapped in
                  *asterisks* (a span may cover several words: *cinco maletas*).

Corrections baked in (Dan, 2026-11-24, after 'Las cinco maletas de mi suegra'):
  1. YELLOW KEYWORDS: the text is uppercased FIRST and the highlight spans are
     inserted afterwards as lowercase <span class="hl">. (The first version
     uppercased the whole block including the tag, producing CLASS="HL", which
     CSS never matches - no keyword ever appeared yellow.) This script asserts
     the lowercase spans exist and fails loudly if they do not.
  2. NO LAG: captions lagged the narration. Every block boundary is shifted
     LEAD seconds earlier and blocks are joined end-to-start, so a block pops
     just BEFORE its first word is heard instead of after it.

Blocks: 1-3 words, closed early on sentence punctuation; minimum on-screen
time 0.28 s (a shorter block is merged into the previous one).
Output: a `const CAPS = [[start, end, "HTML"], ...]` JS array on stdout/file.
"""
import json
import sys

LEAD = 0.12        # seconds the captions lead the voice
MAX_WORDS = 3
MIN_DUR = 0.28
SENT_END = ".!?;:…"


def parse_marked(line):
    """Return [(word, is_keyword)] toggling the keyword flag on '*'."""
    words, on = [], False
    for tok in line.split():
        if tok.startswith("*"):
            on = True
            tok = tok[1:]
        kw = on
        if tok.endswith("*") and len(tok) > 1:
            tok = tok[:-1]
            words.append((tok, kw))
            on = False
        else:
            words.append((tok, kw))
    return words


def main():
    phrases = json.load(open(sys.argv[1]))["phrases"]
    lines = [l.rstrip("\n") for l in open(sys.argv[2]) if l.strip()]
    if len(lines) != len(phrases):
        print(f"WARNING: {len(lines)} script lines vs {len(phrases)} phrases; "
              "aligning by order up to the shorter one.", file=sys.stderr)

    blocks = []  # (start, end, [(word, kw)])
    for ph, line in zip(phrases, lines):
        words = parse_marked(line)
        if not words:
            continue
        t0, t1 = ph["start"], ph["end"]
        step = (t1 - t0) / len(words)
        cur, cur_start = [], t0
        for i, w in enumerate(words):
            cur.append(w)
            w_end = t0 + step * (i + 1)
            closes = (len(cur) >= MAX_WORDS or w[0][-1:] in SENT_END
                      or i == len(words) - 1)
            if closes:
                if blocks and w_end - cur_start < MIN_DUR and i != len(words) - 1:
                    blocks[-1][2].extend(cur)  # too short: merge into previous
                else:
                    blocks.append([cur_start, w_end, list(cur)])
                cur, cur_start = [], w_end

    # apply the lead: shift every boundary earlier, join end-to-start
    out = []
    for i, (s, e, ws) in enumerate(blocks):
        ns = max(0.0, s - LEAD)
        ne = (blocks[i + 1][0] - LEAD) if i + 1 < len(blocks) else e - LEAD
        parts = []
        for word, kw in ws:
            up = word.upper()
            parts.append(f'<span class="hl">{up}</span>' if kw else up)
        out.append((round(ns, 2), round(ne, 2), " ".join(parts)))

    js = "const CAPS = [\n" + "".join(
        f'  [{s}, {e}, "{h.replace(chr(34), chr(92) + chr(34))}"],\n'
        for s, e, h in out) + "];\n"

    n_kw = sum(h.count('class="hl"') for _, _, h in out)
    n_marked = sum(1 for _, line in zip(phrases, lines)
                   for _, kw in parse_marked(line) if kw)
    if n_marked and n_kw == 0:
        sys.exit("ERROR: keywords were marked but no lowercase hl spans were "
                 "produced - refusing to emit captions without highlights.")
    print(f"// {len(out)} blocks, {n_kw} highlighted words, lead {LEAD}s",
          file=sys.stderr)
    if len(sys.argv) > 3:
        open(sys.argv[3], "w").write(js)
    else:
        print(js)


if __name__ == "__main__":
    main()
