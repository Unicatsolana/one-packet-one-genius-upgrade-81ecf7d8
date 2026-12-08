# TEST_RESULTS.md — One Packet, One Genius Upgrade

Bounty: `u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8`
Entry program: `main.py` (stdlib only, writes `$MAKEFUN_OUTPUT_DIR/entry.txt`,
default `/output/entry.txt`).

## Candidates (rubric: concrete real trick / chef-recognisable / sensory vividness / ≤180 chars / no cliche, 0–5 each)

| # | Candidate | Chars | Trick | Chef | Sensory | ≤180 | No cliche | Total |
|---|-----------|-------|-------|------|---------|------|-----------|-------|
| C1 | Bloom the flavour sachet in smoking garlic oil before the water hits it, and the flat packet broth turns fragrant, nutty and slick as a hawker stall's. | 151 | 5 | 5 | 5 | 5 | 4 | 24 |
| C2 | Whisk white miso and a cold knob of butter into the finished broth off the heat until it turns glossy, silky and deeply savoury. | 128 | 5 | 5 | 4 | 5 | 5 | 24 |
| C3 | Char the spring onions in the dry pot until their edges blacken, then pour in the broth and watch it turn smoky, sweet and properly restaurant. | 143 | 4 | 4 | 4 | 5 | 3 | 20 |
| C4 | Fry garlic, chilli flakes and the seasoning powder in hot oil until it crackles, then flood the pan, and the broth arrives smoky, fiery and alive. | 146 | 5 | 4 | 5 | 5 | 3 | 22 |
| C5 | Cook the noodles in half the water, then reduce what's left with a knob of butter until the broth coats each strand like silk. | 126 | 4 | 4 | 3 | 5 | 4 | 20 |
| C6 | Off the heat, whisk white miso and cold butter into the broth until it turns glossy and coats every noodle like silk, rich and deeply savoury. | 142 | 5 | 5 | 4 | 5 | 5 | 24 |

## Winner: C1

> Bloom the flavour sachet in smoking garlic oil before the water hits it, and the flat packet broth turns fragrant, nutty and slick as a hawker stall's.

**Exact character count: 151** (≤180, single sentence, ends with one period).

Why C1 beats the tied C2/C6: same total, but C1 is the only candidate that
scores 5 on sensory vividness — aroma ("smoking garlic oil", "fragrant"),
texture ("slick"), heat ("smoking") and taste ("nutty") all land in one
sentence, and its trick (blooming the dry sachet in hot oil, a tadka-style
tempering) is the freshest of the set: almost every cook just dumps the
powder into water. C2/C6 (miso-butter mount) are strong restaurant
technique but carry no aroma word. C4 loses on freshness (chilli flakes
edge toward the chili-oil cliche the judge penalises); C3's ending
("properly restaurant") is filler; C5 is thin on aroma/taste.

Gap-closing vs the top visible entry ("The Frozen Pan-Juice Cube" — a frozen
stock/drippings cube): C1 does not copy it; it names a different,
equally concrete kitchen-tested trick (bloom the seasoning in oil) with
stronger sensory language, which is exactly the brief's gap-closing plan.

## Local test results

Run on this machine (Python 3.12.3; grader runs Python 3.13 — code is
stdlib-only and version-agnostic; python3.13 is not on PATH here).

| Test | Result |
|------|--------|
| Run 1 → fresh dir (MAKEFUN_OUTPUT_DIR=out1) | entry.txt written, 151 bytes / 151 chars |
| Run 2 → fresh dir (MAKEFUN_OUTPUT_DIR=out2) | entry.txt written, 151 bytes / 151 chars |
| Determinism (cmp of the two entry.txt files) | byte-identical — PASS |
| UTF-8 decode | valid — PASS |
| Character count 1–180 | 151 — PASS |
| Non-whitespace content | yes — PASS |
| Single sentence | yes (one terminal period) — PASS |
| Banned calls (subprocess / socket / urllib / requests / os.system / eval / exec in code) | none — PASS |
| Absolute machine paths in code | none — PASS |
| Output path via env var, default `/output` | respected — PASS (`/output` does not exist on this machine; the grader provides it) |
| `main.py` parses (ast) | clean — PASS |

Fix rounds used: 0 (no test failed).
