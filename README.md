# Loose Piece Radar

A chess blunder-check game. A random position appears; tap every piece that is **hanging** — attacked by the other side and not defended by its own — for both colours, before the clock runs out. The reveal sweeps the board, draws the attacking lines, and explains every answer.

Most club games are lost to a loose piece someone didn't notice. This drills exactly that scan.

## Modes

- **Arcade** — 3 lives, endless. Three perfect boards in a row moves you up a level (more pieces, less time). Every 5th board is a **memory round**: the pieces vanish after a few seconds and you tap the squares from memory. Any miss or wrong tap costs a life. Ends with a rank, from *Patzer* to *Radar grandmaster*.
- **Daily 10** — ten boards, the same for everyone on a given day (seeded from the date), ramping from level 1 to 7 with two memory rounds. Finish to get a shareable emoji grid to paste into your club chat.
- **Practice** — no clock, no lives. Pick level 1–10 and optionally turn on memory boards.

## Scoring

- Perfect board: 100 + 10 × level per hanging piece, plus 5 per second left, plus 150 for correctly calling a board with nothing hanging.
- Perfect boards build a combo: ×1.25 per board in a row, up to ×3.
- Imperfect board: 50 per piece found, combo resets.

Best score, best streak, practice settings, sound and today's daily result are kept in your browser.

## Rules it uses

- A piece hangs if at least one enemy piece attacks it and no friendly piece defends it.
- Kings never count, and neither king starts in check.
- Pins and x-rays are ignored: a pinned piece still counts as a defender.

## Run it

It is one file with no build step. Open `index.html` in a browser, or turn on GitHub Pages for the repo (Settings → Pages → deploy from `main`, root folder) to get a link you can share.
