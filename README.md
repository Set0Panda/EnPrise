# Loose Piece Radar

A chess blunder-check game. A random position appears; tap every piece that is **hanging** — attacked by the other side and not defended by its own — for both colours, before the clock runs out. The reveal sweeps the board, draws the attacking lines, and explains every answer.

Most club games are lost to a loose piece someone didn't notice. This drills exactly that scan.

## Modes

- **Campaign** — a level map of 24 levels in 6 chapters, named after the ranks (Patzer → Radar grandmaster). Each level is 5 boards; 3, 4 or 5 perfect boards earn 1, 2 or 3 stars and unlock the next level. Every level adds pieces and takes time off the clock, and memory boards appear from chapter 3 (two per level from chapter 5).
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
- A king only counts as a defender if it could safely take back. If the square is also covered by another enemy piece, the king can't recapture, so the piece still hangs.
- Kings themselves never count as hanging, and neither king starts in check.
- Pins and x-rays are ignored: a pinned piece still counts as a defender.

## Languages

English, Español, Français, Deutsch, Português, Italiano, 日本語, 中文, 한국어, हिन्दी, Українська and ქართული. The game follows the device language and can be changed with the flag button on the home screen (the same picker as Lane Dodger). To add a language, copy the `en` block in the `I18N` script, translate it, and add a name and flag.

## Run it

It is one file with no build step. Open `index.html` in a browser, or turn on GitHub Pages for the repo (Settings → Pages → deploy from `main`, root folder) to get a link you can share.
