# En Prise

**Play it: https://set0panda.github.io/EnPrise/**

*En prise* is the chess term for a piece the opponent can win by taking it. This is a chess blunder-check game. A position from a real game appears; tap every piece that is **hanging**, for both colours, before the clock runs out: attacked with no defender, or attacked by a cheaper piece, or outnumbered so that the trades win material. The reveal sweeps the board, draws the attacking lines, and explains every answer.

Most club games are lost to a hanging piece someone didn't notice. This drills exactly that scan.

The game used to be called Loose Piece Radar, in a repo named BlunderChecker. The old link, https://set0panda.github.io/BlunderChecker/, now forwards here, and saved progress carries over.

## Modes

- **Campaign** — a level map of 24 levels in 6 chapters, named after the ranks (Patzer → Grandmaster). Each level is 5 boards; 3, 4 or 5 perfect boards earn 1, 2 or 3 stars and unlock the next level. Chapter 1 (levels 1–4) is the gentle start: no clock, a marked piece that isn't hanging is flagged straight away, and a **Hint** button points at the attacker of a hanging piece you haven't found (using it doesn't spoil a perfect board). The clock starts in chapter 2. Every level adds pieces and takes time off the clock, and memory boards appear from chapter 3 (two per level from chapter 5).
- **Arcade** — 3 lives, endless. Three perfect boards in a row moves you up a level (more pieces, and less time until the clock levels off around 13–14 seconds). Every 5th board is a **memory round**: the pieces vanish after a few seconds (4 for a small endgame, up to 10 for a full board) and you tap the squares from memory. Any miss or wrong tap costs a life. Ends with a rank, from *Patzer* to *Grandmaster*.
- **Daily 10** — ten boards, the same for everyone on a given day (seeded from the date), ramping from level 1 to 7 with two memory rounds. Finish to get a shareable emoji grid to paste into your club chat.
- **Guided board** — a new player's first Play opens the How to play position with no clock. The message line walks them through it: tap the undefended black rook, find the white knight (both colours count; it is defended by the pawn d4 but still hangs because a cheaper pawn attacks it, with a pulsing hint after 8 seconds), leave the pawn the king defends, press Done. It can be replayed from How to play.
- **Practice** — no clock, no lives, and a **Hint** button. Pick level 1–10 (the picker shows its piece count, from 3–8 pieces at level 1 to 31–32 at level 10) and optionally turn on memory boards.
- **Hall of Fame** — 12 real positions from famous games, from the Immortal Game (1851) to Kasparov's Immortal (1999). Each is the moment just before a hanging piece was actually taken. Find the hanging pieces, then tap the one that was taken next on the board, then read a short story of the game with a link to its Wikipedia article.
- **My games** — type a Lichess or Chess.com username and it reads that player's last 60 public games (no login, straight from the site to the browser) and turns their own hanging-piece moments into boards: pieces they left hanging and lost for nothing, and hanging pieces of the opponent's they didn't take. Each one links back to the game.

## Boards

**Real games.** Every mode except Hall of Fame and My games uses positions from real games: Lichess arena tournaments of every rating, which Lichess publishes free for any use (CC0). `tools/build_positions.py` replays each game and keeps positions after quiet moves (no capture just made, nobody in check), so a hanging piece is truly loose and not just waiting to be taken back. It keeps at most one position with something hanging and one with nothing hanging per game, and sorts them into the 10 levels by the number of pieces on the board (level 1: up to 8, level 10: 31–32).

- The positions live in `positions/` as chunk files of up to 250 per level, loaded one at a time as needed and saved for offline play. After Done, the Why? list links to the game on Lichess at that move.
- Most real positions have nothing hanging, so those are picked about 1 time in 5.
- Boards are picked at random, and the app remembers the last 8,000 it showed you so they don't repeat.
- Daily 10 is the same set for everyone. It only uses the first chunks (`dailyBase` in `positions/index.json`), which never change. Each level has a fixed shuffled order and every day steps one place along it, so a board doesn't come back for at least 100 days. If today's set can't load, the tile says so instead of quietly giving that player different boards.
- A GitHub Action (`.github/workflows/positions.yml`) adds a fresh chunk of about 2,500 positions every Monday. Published chunks are never edited. To add more by hand: `py -3 tools/build_positions.py --chunks 2`.

**Generated boards** are the fallback when no positions can be loaded (offline before any were saved, or the file opened from disk). They are drawn from a real army (at most 8 pawns, 2 knights, 2 bishops, 2 rooks and a queen per side, every side with at least one piece, a pair of bishops on opposite colours), with neither king in check and a side to move. The number of hanging pieces is picked first, so "nothing hanging" comes up about 12% of the time on the lower levels and other counts are evenly spread. On the most crowded boards (levels 8–10) a position with nothing hanging is rare, as in real games.

My games uses a built-in move checker (verified against the standard perft counts) to replay each game, and only counts pieces that were truly free (no defender, or a king that couldn't take back), so its cards can say "free to take". Without an engine it uses material a few moves later to skip trades and tricks: a blunder must leave the player at least 2 points down five plies on, a missed piece must not have been won anyway within two moves, pawns are left out, and a piece taken back on the square where it just captured or promoted counts as an exchange.

Hall of Fame positions were made by replaying each game's moves from Wikipedia with a strict checker (every move legal and unambiguous, every check and mate marker confirmed), then checked against a published diagram.

## Scoring

- **Both colours, every board:** whose move it is plays no part, so the game doesn't show it. After Done, each side's name shows how many of that colour's hanging pieces you found (✓ 1/1, or 0/1 in amber).
- **Trap warnings:** the Why? list warns when taking a hanging piece is still a mistake, because the piece that takes was the only guard of something worth as much or more (e.g. Qxa7+ leaves the rook it guarded to the king).
- **Clock:** about 20 seconds at level 1, shrinking with the level but never below 12, plus a quarter second for every piece beyond 16 (a full level-10 board gets 14). Campaign levels use the same rule or their own time, whichever is longer; chapter 1 has no clock.
- Perfect board: for each hanging piece 100 + 10 × level, plus a bonus for how hard it was to judge (king can't take back +50, pinned defender or cheaper attacker +75, winning trade +125); plus 5 per piece on the board, 5 per second left, and 150 for correctly calling a board with nothing hanging.
- Perfect boards build a combo: ×1.25 per board in a row, up to ×3.
- Imperfect board: 50 per piece found, combo resets.

Campaign stars, best scores and streaks, solved Hall of Fame and My games boards, settings and today's daily result are kept in your browser, on this device only.

**Play counts.** The live site sends anonymous counts to [GoatCounter](https://enprise.goatcounter.com), the same way as Drone Dash: no cookies, no script from another site, and nothing about the player (never an account name). It counts visits (`/` in a browser, `/app` when installed), games started (`start/<mode>`), how they end (`end/campaign/level-5/2-stars`, `end/arcade/out/level-4`, `end/daily/7-of-10`), quits part-way (`quit/daily/board-3`), the guided board (`tut/done`, `tut/left`), shares, installs, updates from the banner and My games loads by site. Local copies and `tests.html` are never counted. To stop counting your own plays, open the game once with `#nostats` on the address (`#stats` turns it back on).

- **Daily streak:** days in a row with a finished Daily show as 🔥 on the Daily tile, the results and the share text (from 2 days). It survives until a whole day is missed.
- **Continue a game:** a campaign level, Daily or Arcade run closed part-way (app shut, page reloaded) shows "Board N in progress · tap to continue" on its home tile (Play for the campaign). The interrupted board comes back as it was; a game closed on its last result goes straight to the results. Quitting clears it. Kept in `localStorage` under `lpr-snap`; a Daily only resumes on its own day.
- **Play as Black** (Settings, off by default): turns the board so Black is at the bottom, with labels, arrows, side bars and arrow keys following.
- **Show last move** (Settings, off by default): highlights the move just played in the real game. It's a hint, since the piece that moved is often the one left hanging.
- **Missed most:** the results screen names the kind of hanging piece you missed most that game (free pieces, king can't take back, pinned defenders, cheaper attackers or winning trades), so you know what to work on.

## Comfort and accessibility

- **Colour-blind safe by default.** Found pieces are blue, wrong taps orange and missed pieces yellow, and each marked square also gets a ✓, ✕ or ? so colour is never the only clue. The shared daily grid uses 🟦🟨⬛. **Classic colours** in Settings switches back to green and red.
- **3-2-1 countdown** before the first timed board, with the level name, so the clock doesn't start before you're ready. Titles like "Memory round" show over the covered board before the pieces appear, never over the pieces while the clock runs.
- **How to play** shows a real example board with its hanging pieces marked, a "When is a piece hanging?" box with the three cases (undefended: hanging; defended but attacked by a cheaper piece: hanging; defended and attacked only by equal or dearer pieces: safe) and the piece values, three short steps and the exact rules. On phones and when it doesn't fit side by side it is split into pages. The button that ends a board is called **Done** in English (and 確認 in Japanese), because "check" means attacking the king in chess. First-time visitors get a small "New here? See how to play" link on the home screen instead of a pop-up; it goes away once they open How to play or finish a board.
- **Fits the screen.** Every screen is laid out to fit phones, tablets and computers in either orientation without scrolling; it only scrolls if something truly doesn't fit.
- **Keyboard play.** Arrow keys move between squares, Home/End and Page Up/Page Down jump along a row or column, Space marks a piece and Enter checks the board. **H** gives a hint (where the Hint button shows), **W** opens the explanation, and **?** opens How to play (not while a clock is running). How to play lists these keys on computers with a mouse.
- **Screen readers.** Every square says its piece and whether it's marked; after a board, each square says found, not hanging or missed, and results are read out.
- **Settings:** sound, vibration, board coordinates, **Relaxed clock** (50% more time per board, not in the daily), **Reduce motion**, **Larger text** and **Classic colours**.

## Rules it uses

A piece hangs if the other side can win material by taking it. Values: pawn 1, knight and bishop 3, rook 5, queen 9.

- **No defender.** At least one enemy piece attacks it and no friendly piece defends it.
- **Cheaper attacker.** An enemy piece worth less attacks it, even if it is defended (a rook attacked by a pawn hangs).
- **Losing trades.** Otherwise the exchange on its square is played out, each side taking back with its cheapest piece first and stopping when carrying on would lose. If the attacker comes out ahead, the piece hangs (a pawn attacked by two rooks and defended by one rook hangs; a pawn attacked by two knights and defended by a pawn doesn't).
- Only legal captures count. A piece pinned to its own king can't take or take back, and a king can't take back on a square another enemy piece covers.
- X-rays count: pieces lined up behind each other (doubled rooks, a queen behind a bishop) join the exchange as the piece in front is traded off.
- Kings themselves never count as hanging, and neither king starts in check.

The reveal names which of these applies to every piece. Red arrows show the attackers; blue dashed lines show the defenders that take back, including for any piece you marked that was actually safe. The Why? list opens beside or under the board so the lines stay in view; tap an explanation to see only that piece's lines. Pieces that only join from behind another piece are marked "from behind".

## Tests

Open `tests.html` (served over http, like the game) to run the rule tests in the browser. It loads the real game and checks the rule cases above (pins and x-rays included, and equal attackers where the choice of which one takes back matters), the How to play example, every stored real-game position (both kings present, the right level, and the game's rules finding as many hanging pieces as the builder), that the Daily gives the same set for a given day, that the piece actually taken in each Hall of Fame game counts as hanging, 400 generated boards (valid armies, no king in check, answers matching the rules), and the My games move checker against the standard perft counts.

Below the quick tests, **Run long tests** (or `tests.html?long=1`) runs the heavier checks in about 3–5 minutes: a sweep of 1,000,000 random boards through the rules (each answer must match its mirror image, kings never hang, and no capture that a cheaper piece makes or that nothing can answer is ever missed), 2,000 generated fallback boards, and a bot that plays the guided board, a campaign level, the Daily, an Arcade run to game over, Practice, the Hall of Fame and My games through real taps, checking the board never moves at Done. Keep the tab in front while the bot plays, since the game's clock pauses in a hidden tab. Saved progress is backed up first and put back afterwards. `&boards=N` runs a shorter sweep.

## Languages

English, Español, Français, Deutsch, Português, Italiano, 日本語, 中文, 한국어, हिन्दी, Українська and ქართული. The game follows the device language and can be changed with the flag button on the home screen. To add a language, copy the `en` block in the `I18N` script, translate it, and add a name and flag.

## Run it

It is one file with no build step. Open `index.html` in a browser. The live site is GitHub Pages deploying from `main`, root folder: https://set0panda.github.io/EnPrise/

## Install as an app

On the live site, **Install app** on the home screen adds it to a phone or computer like a normal app: its own icon, full screen, and it works offline. Chrome, Edge and Samsung Internet show their install prompt; elsewhere it explains the browser menu (on iPhone and iPad: Share → Add to Home Screen, in Safari). Long-press the icon for shortcuts to the Daily 10, Arcade and Hall of Fame.

- `manifest.webmanifest`: name, colours, icons, shortcuts and store-style screenshots.
- `sw.js`: offline support. The page is always fetched fresh when online, so updates arrive on the next open; bump `VERSION` in it to clear old caches.
- **New version banner:** `index.html` carries a build stamp (`<meta name="build">`). A copy left open (a tab, an installed app) checks every 30 minutes and whenever it comes back into view; if the stamp online differs, the home screen shows "A new version is ready · Update". **Bump the stamp on every release.**
- `fonts/`: Archivo and Inter, self-hosted (Latin and Cyrillic subsets from Google Fonts) under the SIL Open Font License, with their license files. The game makes no requests to other sites except My games, which reads from Lichess or Chess.com when you ask it to.
- Offline needs the page served over http(s); opening `index.html` as a file still works, just without the app parts.
