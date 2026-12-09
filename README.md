# En Prise

**Play it: https://set0panda.github.io/EnPrise/**

*En prise* is the chess term for a piece that can be taken for free. This is a chess blunder-check game. A random position appears; tap every piece that is **hanging** — attacked by the other side and not defended by its own — for both colours, before the clock runs out. The reveal sweeps the board, draws the attacking lines, and explains every answer.

Most club games are lost to a hanging piece someone didn't notice. This drills exactly that scan.

The game used to be called Loose Piece Radar, in a repo named BlunderChecker. The old link, https://set0panda.github.io/BlunderChecker/, now forwards here, and saved progress carries over.

## Modes

- **Campaign** — a level map of 24 levels in 6 chapters, named after the ranks (Patzer → Radar grandmaster). Each level is 5 boards; 3, 4 or 5 perfect boards earn 1, 2 or 3 stars and unlock the next level. Every level adds pieces and takes time off the clock, and memory boards appear from chapter 3 (two per level from chapter 5).
- **Arcade** — 3 lives, endless. Three perfect boards in a row moves you up a level (more pieces, less time). Every 5th board is a **memory round**: the pieces vanish after a few seconds and you tap the squares from memory. Any miss or wrong tap costs a life. Ends with a rank, from *Patzer* to *Radar grandmaster*.
- **Daily 10** — ten boards, the same for everyone on a given day (seeded from the date), ramping from level 1 to 7 with two memory rounds. Finish to get a shareable emoji grid to paste into your club chat.
- **Practice** — no clock, no lives. Pick level 1–10 and optionally turn on memory boards.
- **Hall of Fame** — 12 real positions from famous games, from the Immortal Game (1851) to Kasparov's Immortal (1999). Each is the moment just before a hanging piece was actually taken. Find the hanging pieces, guess which one was taken next, then read a short story of the game with a link to its Wikipedia article.
- **My games** — type a Lichess or Chess.com username and it reads that player's last 60 public games (no login, straight from the site to the browser) and turns their own hanging-piece moments into boards: pieces they left hanging and lost for nothing, and hanging pieces of the opponent's they didn't take. Each one links back to the game.

## Boards

Random boards are drawn from a real army (at most 8 pawns, 2 knights, 2 bishops, 2 rooks and a queen per side, every side with at least one piece, a pair of bishops on opposite colours), with neither king in check and a side to move. The number of hanging pieces is picked first, so "nothing hanging" comes up about 12% of the time and other counts are evenly spread.

My games uses a built-in move checker (verified against the standard perft counts) to replay each game, and the same hanging-piece rules as the rest of the game. Without an engine it uses material a few moves later to skip trades and tricks: a blunder must leave the player at least 2 points down five plies on, a missed piece must not have been won anyway within two moves, pawns are left out, and a piece taken back on the square where it just captured or promoted counts as an exchange.

Hall of Fame positions were made by replaying each game's moves from Wikipedia with a strict checker (every move legal and unambiguous, every check and mate marker confirmed), then checked against a published diagram.

## Scoring

- Perfect board: 100 + 10 × level per hanging piece, plus 5 per second left, plus 150 for correctly calling a board with nothing hanging.
- Perfect boards build a combo: ×1.25 per board in a row, up to ×3.
- Imperfect board: 50 per piece found, combo resets.

Campaign stars, best scores and streaks, solved Hall of Fame and My games boards, settings and today's daily result are kept in your browser, on this device only.

## Comfort and accessibility

- **Colour-blind safe by default.** Found pieces are blue, wrong taps orange and missed pieces yellow, and each marked square also gets a ✓, ✕ or ? so colour is never the only clue. The shared daily grid uses 🟦🟨⬛. **Classic colours** in Settings switches back to green and red.
- **3-2-1 countdown** before the first timed board, so the clock doesn't start before you're ready.
- **How to play** shows a real example board with its hanging pieces marked, three short steps and the exact rules.
- **Fits the screen.** Every screen is laid out to fit phones, tablets and computers in either orientation without scrolling; it only scrolls if something truly doesn't fit.
- **Keyboard play.** Arrow keys move between squares, Home/End and Page Up/Page Down jump along a row or column, Space marks a piece and Enter checks the board.
- **Screen readers.** Every square says its piece and whether it's marked; after a board, each square says found, not hanging or missed, and results are read out.
- **Settings:** sound, vibration, board coordinates, **Relaxed clock** (50% more time per board, not in the daily), **Reduce motion**, **Larger text** and **Classic colours**.

## Rules it uses

- A piece hangs if at least one enemy piece attacks it and no friendly piece defends it.
- A king only counts as a defender if it could safely take back. If the square is also covered by another enemy piece, the king can't recapture, so the piece still hangs.
- Kings themselves never count as hanging, and neither king starts in check.
- Pins and x-rays are ignored: a pinned piece still counts as a defender.

## Languages

English, Español, Français, Deutsch, Português, Italiano, 日本語, 中文, 한국어, हिन्दी, Українська and ქართული. The game follows the device language and can be changed with the flag button on the home screen. To add a language, copy the `en` block in the `I18N` script, translate it, and add a name and flag.

## Run it

It is one file with no build step. Open `index.html` in a browser. The live site is GitHub Pages deploying from `main`, root folder: https://set0panda.github.io/EnPrise/

## Install as an app

On the live site, **Install app** on the home screen adds it to a phone or computer like a normal app: its own icon, full screen, and it works offline. Chrome, Edge and Samsung Internet show their install prompt; elsewhere it explains the browser menu (on iPhone and iPad: Share → Add to Home Screen, in Safari). Long-press the icon for shortcuts to the Daily 10, Arcade and Hall of Fame.

- `manifest.webmanifest`: name, colours, icons, shortcuts and store-style screenshots.
- `sw.js`: offline support. The page is always fetched fresh when online, so updates arrive on the next open; bump `VERSION` in it to clear old caches.
- Offline needs the page served over http(s); opening `index.html` as a file still works, just without the app parts.
