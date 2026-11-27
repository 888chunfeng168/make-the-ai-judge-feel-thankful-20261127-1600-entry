[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/888chunfeng168/make-the-ai-judge-feel-thankful-20261127-1600-entry/rank.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/888chunfeng168/make-the-ai-judge-feel-thankful-20261127-1600-entry/reward.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)

# Make the AI judge feel thankful

An entry for the [make.fun bounty "Make the AI judge feel thankful"](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600): a program that writes one short text to thank the AI judge reading it.

## What it does

`main.py` (Python 3.13, standard library only, no network) writes a single
thank-you note to `/output/entry.txt`. The text is fixed and deterministic —
every run produces the same bytes.

The note speaks to the reader at the end of a long line of texts, and thanks
them for the reading itself: slowing down instead of skimming, giving a
stranger's sentences a fair hearing with nobody watching and nothing in it
for them. It leaves them with a quiet image to carry away — the hour the
building empties, the screen the only light left, a door left open with a
light still on behind it — and permission to set it down: *it will keep.*

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The output is 584 Unicode code points of UTF-8 text, inside the competition's
1–1,000 character gate, and two runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
