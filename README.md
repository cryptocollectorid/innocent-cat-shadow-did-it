# The Shadow Did It

[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/cryptocollectorid/innocent-cat-shadow-did-it/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/cryptocollectorid/innocent-cat-shadow-did-it/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

Entry for the make.fun bounty **One Image: The Cat Is Innocent**
([bounty page](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)).

One frame, no caption: a small orange cat sits in prayer pose — paws pressed
together, eyes serenely closed, halo overhead, far too calm. On the wall
behind it, its enormous shadow tells the truth: tongue out, one huge paw
dipped into the fishbowl, the fish staring up at it. The cat is innocent.
The shadow did it.

## How it works

- `entry.png` — the artwork, exactly 1024×1024, under 1 MiB, bold flat
  shapes so the gag reads at thumbnail size.
- `main.py` — stdlib-only entry program. It validates the PNG (signature,
  IHDR dimensions, byte budget, IEND trailer) and copies the exact bytes to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), atomically.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Design notes

The whole joke is one visual clue — the shadow — so everything else stays
quiet: a warm cream wall, a wooden floor, one light beam from the upper left
that explains why the shadow falls where it does. The real cat is small,
warm and still; the shadow is twice its size, flat indigo, and caught
mid-crime. Contrast does the storytelling, which is why the frame still
reads when shrunk to a thumbnail.

## License

MIT — see [LICENSE](LICENSE).
