"""Builds En Prise's pool of real-game positions.

Reads finished Lichess arena tournaments (standard chess, any rating), replays every game and keeps
positions after quiet moves (no capture just made, nobody in check), so a piece that "hangs" is really
loose and not just waiting to be taken back. Each position goes into one of 10 levels by how many pieces
are on the board. Positions are written as chunk files of up to 250 per level:

  positions/index.json   {"v":1,"chunks":N,"dailyBase":K,"tours":[ids already used]}
  positions/N.json       {"v":1,"L":[[level 1 records], ..., [level 10 records]]}
  record                 [board part of a FEN, Lichess game id, ply, number of hanging pieces,
                          last move from-square, to-square (0 = a8 ... 63 = h1)]

Chunks are never changed once published, so the Daily (which only uses chunks 1..dailyBase) is the same
for everyone. Run with --chunks N to add N new chunks. Standard library only; games are CC0 Lichess data.

The hanging rule here mirrors hangInfo() in index.html (legal captures, pins, x-rays, king can't take a
guarded piece); tests.html checks that both agree on every stored position.
"""
import json, os, random, sys, time, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'positions')
UA = 'enprise-positions/1.0 (+https://github.com/Set0Panda/EnPrise)'
PER_LEVEL = 250
XV = {'p': 1, 'n': 3, 'b': 3, 'r': 5, 'q': 9, 'k': 100}
DI = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
OR = [(1, 0), (-1, 0), (0, 1), (0, -1)]
NJ = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
KJ = [(1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, 0), (-1, -1)]
opp = lambda c: 'b' if c == 'w' else 'w'
on = lambda r, f: 0 <= r < 8 and 0 <= f < 8
# board: list of 64, index 0 = a8, 63 = h1 (same as the game); piece = (colour, type)


def level_of(n):
    for lv, top in enumerate([8, 11, 14, 17, 20, 23, 26, 28, 30, 32], 1):
        if n <= top:
            return lv
    return 10


def hitters(B, s, c):
    r, f, o = s >> 3, s & 7, []
    def chk(i, ts):
        p = B[i]
        if p and p[0] == c and p[1] in ts:
            o.append(i)
    pr = r + 1 if c == 'w' else r - 1
    for df in (-1, 1):
        if on(pr, f + df):
            chk(pr * 8 + f + df, 'p')
    for a, b in NJ:
        if on(r + a, f + b):
            chk((r + a) * 8 + f + b, 'n')
    for a, b in KJ:
        if on(r + a, f + b):
            chk((r + a) * 8 + f + b, 'k')
    for ds, ts in ((OR, 'rq'), (DI, 'bq')):
        for a, b in ds:
            rr, ff = r + a, f + b
            while on(rr, ff):
                i = rr * 8 + ff
                if B[i]:
                    chk(i, ts)
                    break
                rr += a
                ff += b
    return o


def king_at(B, c):
    for i, p in enumerate(B):
        if p and p[0] == c and p[1] == 'k':
            return i
    return -1


def take_on(B, s, a):
    c = B[a][0]
    B2 = B[:]
    B2[s] = B2[a]
    B2[a] = None
    k = s if B2[s][1] == 'k' else king_at(B2, c)
    return None if k < 0 or hitters(B2, k, opp(c)) else B2


def swap(B, s, c, d=0):
    # same as the game: the cheapest pieces are tried, and when several are worth the same each is tried
    # (taking with one rook can release a pin that the other keeps) and the best kept
    if d >= 32:
        return 0
    best, val, found = 0, -1, False
    for a in sorted(hitters(B, s, c), key=lambda x: XV[B[x][1]]):
        if found and XV[B[a][1]] > val:
            break
        B2 = take_on(B, s, a)
        if not B2:
            continue
        found, val = True, XV[B[a][1]]
        best = max(best, XV[B[s][1]] - swap(B2, s, opp(c), d + 1))
    return best


def hanging_count(B):
    n = 0
    for i, P in enumerate(B):
        if not P or P[1] == 'k':
            continue
        best = 0
        for a in hitters(B, i, opp(P[0])):
            B2 = take_on(B, i, a)
            if B2:
                best = max(best, XV[P[1]] - swap(B2, i, P[0]))
        if best > 0:
            n += 1
    return n


# ---- replaying SAN ----
def start():
    B = [None] * 64
    for f, t in enumerate('rnbqkbnr'):
        B[f] = ('b', t)
        B[56 + f] = ('w', t)
        B[8 + f] = ('b', 'p')
        B[48 + f] = ('w', 'p')
    return B


def targets(B, i):
    """Squares the piece on i could move to (ignoring pins), pawn pushes included."""
    c, t = B[i]
    r, f, out = i >> 3, i & 7, []
    if t == 'p':
        d = -1 if c == 'w' else 1
        if on(r + d, f) and not B[(r + d) * 8 + f]:
            out.append((r + d) * 8 + f)
            home = 6 if c == 'w' else 1
            if r == home and not B[(r + 2 * d) * 8 + f]:
                out.append((r + 2 * d) * 8 + f)
        return out
    if t in 'nk':
        for a, b in (NJ if t == 'n' else KJ):
            if on(r + a, f + b):
                out.append((r + a) * 8 + f + b)
        return out
    for a, b in (DI if t == 'b' else OR if t == 'r' else DI + OR):
        rr, ff = r + a, f + b
        while on(rr, ff):
            out.append(rr * 8 + ff)
            if B[rr * 8 + ff]:
                break
            rr += a
            ff += b
    return out


def sq(s):
    return (8 - int(s[1])) * 8 + 'abcdefgh'.index(s[0])


def play(B, san, c, ep):
    """Plays one SAN move for colour c. Returns (board, captured?, new ep square, (from, to))."""
    s = san.rstrip('+#!?')
    B = B[:]
    if s in ('O-O', 'O-O-O'):
        r = 7 if c == 'w' else 0
        kf, rf, kt, rt = (4, 7, 6, 5) if s == 'O-O' else (4, 0, 2, 3)
        B[r * 8 + kt], B[r * 8 + rt] = B[r * 8 + kf], B[r * 8 + rf]
        B[r * 8 + kf] = B[r * 8 + rf] = None
        return B, False, -1, (r * 8 + kf, r * 8 + kt)
    promo = None
    if '=' in s:
        s, promo = s.split('=')
        promo = promo.lower()
    t = 'p'
    if s[0] in 'NBRQK':
        t, s = s[0].lower(), s[1:]
    to = sq(s[-2:])
    dis = s[:-2].replace('x', '')
    cands = []
    for i, p in enumerate(B):
        if not p or p != (c, t):
            continue
        if dis and any((ch in 'abcdefgh' and 'abcdefgh'[i & 7] != ch) or (ch in '12345678' and str(8 - (i >> 3)) != ch) for ch in dis):
            continue
        if t == 'p':
            d = -1 if c == 'w' else 1
            if 'x' in san:
                ok = (to >> 3) == (i >> 3) + d and abs((to & 7) - (i & 7)) == 1
            else:
                ok = to in targets(B, i)
        else:
            ok = to in targets(B, i)
        if not ok:
            continue
        B2 = B[:]
        cap = B2[to] is not None
        if t == 'p' and to == ep and not B2[to]:
            B2[(i & ~7) + (to & 7)] = None
            cap = True
        B2[to], B2[i] = B2[i], None
        k = king_at(B2, c)
        if k >= 0 and hitters(B2, k, opp(c)):
            continue
        if promo:
            B2[to] = (c, promo)
        nep = (i + to) // 2 if t == 'p' and abs(to - i) == 16 else -1
        cands.append((B2, cap, nep, (i, to)))
    if len(cands) != 1:
        raise ValueError('bad move ' + san)
    return cands[0]


def fen(B):
    rows = []
    for r in range(8):
        row, e = '', 0
        for f in range(8):
            p = B[r * 8 + f]
            if not p:
                e += 1
                continue
            if e:
                row += str(e)
                e = 0
            row += p[1].upper() if p[0] == 'w' else p[1]
        rows.append(row + (str(e) if e else ''))
    return '/'.join(rows)


def positions_of(game):
    """Up to two positions from one game: one with something hanging, one without, far apart."""
    sans = game['moves'].split()
    B, c, ep, out = start(), 'w', -1, []
    for ply, san in enumerate(sans, 1):
        B, cap, ep, mv = play(B, san, c, ep)
        c = opp(c)
        if ply < 12 or cap or '+' in san or '#' in san:
            continue
        if hitters(B, king_at(B, c), opp(c)):
            continue
        out.append((ply, B, mv))
    if not out:
        return []
    random.shuffle(out)
    hung = [(p, b, h, m) for p, b, m in out for h in [hanging_count(b)] if 0 < h <= 4][:1]
    calm = [(p, b, 0, m) for p, b, m in out if hanging_count(b) == 0 and all(abs(p - q) > 8 for q, _, _, _ in hung)][:1]
    return [[fen(b), game['id'], p, h, m[0], m[1]] for p, b, h, m in hung + calm]


# ---- Lichess ----
def get(url, ndjson=False):
    for attempt in range(5):
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/x-ndjson' if ndjson else 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                if ndjson:
                    return [json.loads(l) for l in r.read().decode('utf-8').splitlines() if l.strip()]
                return json.loads(r.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(65)
                continue
            raise
    raise RuntimeError('rate limited')


def tournaments(used):
    d = get('https://lichess.org/api/tournament')
    ts = [t for t in d['finished'] if t.get('variant', {}).get('key') == 'standard' and not t.get('position')
          and t.get('perf', {}).get('key') in ('bullet', 'blitz', 'rapid', 'classical') and t['id'] not in used
          and t.get('nbPlayers', 0) >= 20]
    # slower games first: fewer random blunders, more real positions
    order = {'classical': 0, 'rapid': 1, 'blitz': 2, 'bullet': 3}
    return sorted(ts, key=lambda t: order[t['perf']['key']])


def main():
    want = int(sys.argv[sys.argv.index('--chunks') + 1]) if '--chunks' in sys.argv else 1
    os.makedirs(ROOT, exist_ok=True)
    ip = os.path.join(ROOT, 'index.json')
    idx = json.load(open(ip, encoding='utf-8')) if os.path.exists(ip) else {'v': 1, 'chunks': 0, 'dailyBase': 0, 'tours': []}
    seen = set()
    for k in range(1, idx['chunks'] + 1):
        for lv in json.load(open(os.path.join(ROOT, f'{k}.json'), encoding='utf-8'))['L']:
            seen.update(r[0] for r in lv)
    pool = [[] for _ in range(10)]
    need = PER_LEVEL * want
    used = set(idx['tours'])
    order = list(idx['tours'])
    for t in tournaments(used):
        if all(len(p) >= need for p in pool[:9]):  # level 10 (31-32 pieces) is rare after move 6
            break
        print('tournament', t['id'], t['perf']['key'], t['nbPlayers'], 'players', flush=True)
        games = get(f"https://lichess.org/api/tournament/{t['id']}/games?moves=true&clocks=false&evals=false&opening=false", True)
        used.add(t['id'])
        order.append(t['id'])
        for g in games:
            if g.get('variant') != 'standard' or g.get('initialFen') or len(g.get('moves', '').split()) < 20:
                continue
            try:
                recs = positions_of(g)
            except ValueError:
                continue
            for r in recs:
                n = sum(ch.isalpha() for ch in r[0])
                lv = level_of(n) - 1
                if r[0] not in seen and len(pool[lv]) < need:
                    seen.add(r[0])
                    pool[lv].append(r)
        print('  per level:', [len(p) for p in pool], flush=True)
        time.sleep(2)
    for lv in pool:
        random.shuffle(lv)
    made = 0
    for k in range(want):
        part = [lv[k::want][:PER_LEVEL] for lv in pool]  # an even share of every level in each chunk
        if sum(map(len, part)) < PER_LEVEL * 5:
            break
        idx['chunks'] += 1
        made += 1
        with open(os.path.join(ROOT, f"{idx['chunks']}.json"), 'w', encoding='utf-8', newline='\n') as f:
            json.dump({'v': 1, 'L': part}, f, separators=(',', ':'))
    if not idx['dailyBase']:
        idx['dailyBase'] = idx['chunks']
    idx['tours'] = order[-500:]
    with open(ip, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(idx, f, separators=(',', ':'))
    print('added', made, 'chunks; total', idx['chunks'])


if __name__ == '__main__':
    main()
