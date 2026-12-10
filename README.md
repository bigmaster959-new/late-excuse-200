# Late Excuse 200

![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/bigmaster959-new/late-excuse-200/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/bigmaster959-new/late-excuse-200/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

## The excuse

> Sorry — my GPS rerouted me through a wedding, a parade, and a goose funeral, and I was too polite to leave any of them early.

125 characters, one line.

## Why it's funny

It takes the most boring excuse in the world ("the GPS sent me the wrong way") and escalates it into three increasingly absurd events, then lands the joke on a completely straight-faced virtue: politeness. Nobody is late because they were *too polite* — and nobody holds a funeral for a goose. The line works because the narrator treats all of it as perfectly reasonable, which is exactly how a real excuse sounds when you are trying very hard not to laugh at it yourself.

## Run it

```sh
python3 main.py
```

`main.py` writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then reads the file back and validates it: UTF-8, non-empty, a single line, no control characters, at most 200 characters, and mode `0644`. Any failed check exits non-zero and no invalid output is left standing.
