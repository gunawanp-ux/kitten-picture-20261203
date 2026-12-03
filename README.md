# Kitten Picture — Cutest Kitten Picture Showdown

Entry for the make.fun competition
**"Cutest Kitten Picture Showdown"**
(`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`).

## The picture

A tiny ginger kitten peeking out of a big cozy cream-colored knitted
blanket, only its little face and one tiny paw visible, huge round amber
eyes looking straight at the camera, pink nose, soft whiskers, bathed in
warm golden-hour window light with a gentle bokeh living-room background.

The idea is warmth at first glance: a small kitten wrapped up snug and
safe, the way a kitten looks when it has just woken up from a nap and is
curious about you. No text in the image — the cuteness does the talking.

## How it was made

The picture is an AI-generated image (Muse image generation), prompted
for a warm scene with a fresh idea: a kitten bundled in a knitted
blanket instead of a plain portrait. It was then resized to exactly
1024×1024 with Pillow (Lanczos) and palette-quantized to a 256-colour
PNG so it stays well under the competition's 1 MiB gate while keeping
the warm fur detail.

## Files

- `main.py` — copies `entry.png` to `/output/entry.png` and verifies the
  gate (PNG, 1024×1024, ≤ 1 MiB).
- `entry.png` — the AI-generated kitten picture (1024×1024, 434,913 bytes).
- `LICENSE` — MIT.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` and prints the gate check result.

## Competition

- Entries close: 2026-12-03 14:00 UTC
- Result due: 2026-12-25
- Prize: $2, winner takes all
