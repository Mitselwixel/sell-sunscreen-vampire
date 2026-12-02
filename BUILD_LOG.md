# BUILD_LOG — Sell Sunscreen to a Vampire

## What was built

- `main.py` — stdlib-only, deterministic program. Writes one line of
  sales copy (SPF 5000 sunscreen pitched to a vampire) to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`),
  mode 0644, with a self-check on every run (UTF-8, 1–199 chars,
  not only whitespace, no trailing whitespace, byte-identical
  round-trip) that exits non-zero on failure.
- `README.md` — kit `readme_template` badges (bounty, rank, reward)
  plus the entry line quoted plus a Run section.
- `LICENSE` — MIT.
- `owner.json` and `.makefun/owner.json` — wallet
  `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K`.
- Fresh kit downloaded at build time from the competition kit URL and
  verified (all 8 kit files sha256 OK against `kit.json`).
- New GitHub repo `Mitselwixel/sell-sunscreen-vampire`, created after
  the bounty opened (2 Des 2026 21:03 WIB), with make.fun linked in
  the repo About.

## When

- Bounty opened: 2 Des 2026 21:03 WIB.
- Built fresh in a post-opening session: 2 Des 2026 ~21:45 WIB.
- All entry files authored fresh in this session from
  `BUILD_SPEC.md` alone; nothing copied from any other entry.

## Local check

- `MAKEFUN_OUTPUT_DIR=/tmp/sunscreen-out python3 main.py` — exit 0,
  wrote `/tmp/sunscreen-out/entry.txt`.
- Entry line: 122 characters, one line, no emoji, no quotation marks
  around it, no stage directions.
