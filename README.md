# Brewed to Perfection: A Sleepy Owl Barista's First Latte Art

[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/kertsada-cyber-crime/sleepy-owl-latte-art/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/kertsada-cyber-crime/sleepy-owl-latte-art/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

Entry for the [make.fun bounty "Brewed to Perfection: A Sleepy Owl Barista's First Latte Art"](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db).

## The picture

A tiny, sleepy owl barista in a cozy morning cafe — apron on, one eye
half-shut, feathers slightly ruffled — carefully pours steamed milk from a
steel pitcher into a big ceramic mug. The result: a hilariously crooked
heart. One lobe much bigger than the other, tilted, with a stray drip of
foam escaping. The chalkboard behind him reads "1st latte art! / today:
hearts / (ish)".

![Sleepy owl barista pouring a crooked-heart latte](entry.png)

## How it works

`main.py` is stdlib-only. The artwork (`entry.png`, 1024×1024, an original
illustration drawn from scratch) ships in this repository; the program
copies it to `/output/entry.png`, verifies it is a whole PNG of the
required size, and confirms the copy is byte-identical.

```sh
python3 -P -s main.py
```

## Files

- `main.py` — entrypoint (stdlib only)
- `entry.png` — the artwork, 1024×1024
- `LICENSE` — MIT
