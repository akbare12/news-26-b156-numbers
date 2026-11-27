# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b156-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b156-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10+ regions, drawn from Reuters, AP, BBC, CNN, UKMTO,
FCC, ONS and KCNA reporting of that day. Entry for trial account b156,
repository `akbare12/news-26-b156-numbers`.

## The day in three stories

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather
   postponement in the parade's history; 60 mph gusts ground the giant
   balloons until Saturday 28 November.
2. **IRGC claims two tankers hit by mines in the Strait of Hormuz** —
   one a supertanker carrying over 2 million barrels; Brent crude rose
   to $93.8 a barrel.
3. **Trump tariffs: markets rebound** — global stocks rise as the new
   tariff salvo on 14 partners is judged less harsh than feared.

Below them: 10 regional cards (Gaza, Kyiv, Bogor, Jerusalem, Pyongyang,
Washington, London, Moscow, Bangkok, Cologne), a panorama world map with
12 numbered pins, 37 more stories in ALSO, a DATE CHECK strip naming the
seven near-miss stories that are *not* 26 November news (COP31, Shenzhou-24,
Cairo tanker, Cartagena, Australia–Solomon, UK energy cap, Huawei), a
timeline and sources.

## Layout (V152)

Masthead + DATE CHECK strip; three hero bands stacked full-width (art on
the right, text on the left); 10 cards in a 5×2 grid; a full-width panorama
map strip with a legend line; ALSO in four columns; timeline strip; footer.
Every story carries a literal [C] / [R] / [CL] tag. Map pins 1 (NYC) and
11 (Washington) draw at offset centres with short leader lines back to
their true points — their geographic points are only ~8.6 px apart, less
than a pin diameter — and gen.py asserts drawn pin circles never overlap.

## Build

```sh
python3 gen.py        # renders entry.png (1024x1024, Pillow, build-time only)
python3 main.py       # stdlib-only copy to $MAKEFUN_OUTPUT_DIR/entry.png
```

`main.py` uses only `os` and `shutil` — no Pillow, no numpy — so it runs
in the grader's stdlib-only sandbox. `gen.py` asserts text fits inside its
parent box, art never overlaps text, every map pin sits on a drawn land
pixel (checked per-pixel, not point-in-polygon), timeline labels are
unique, and the seven banned stories appear only in DATE CHECK.

## Verification

- `python3 gen.py` — all asserts pass, deterministic output
  (sha256 `b848d1d4bb7375f22311f60c66abcd9079d097e84780fabed1dbd3e6c159e8a8`,
  163,240 bytes, 1024×1024). Revision 27 Nov 2026: pins 1/11 offset with
  leader lines + pin-vs-pin assert; ALSO #32 now the Eisenkot coalition
  deal (the NATO AWACS item was a 23 Nov story, not 26 Nov).
- Stdlib-venv simulation (venv without Pillow, different cwd, empty out
  dir, read-only repo copy): exit 0, output sha matches the repo file.
- Negative tests pass: banned story in ALSO, duplicate timeline label,
  pin placed in the ocean, a second Ras Tanura mention, and a DATE CHECK
  missing a banned story are all refused by asserts.
