# Tiny checkers for make.fun (MIT). Board: 32 letters in the env's square
# order, "." empty, b/B black man/king, w/W white man/king.
NAME = []
NB = []  # NB[s]: (step, jump) squares per direction, -1 off the board
K = []  # king centrality
R = (6, 0, 2, 4, 7, 11, 16)  # man bonus by ranks advanced
for s in range(32):
 r, f = s >> 2, s % 4 * 2 + (s >> 2 & 1)
 NAME.append("abcdefgh"[f] + str(r + 1))
 K.append(8 - abs(2 * r - 7) - abs(2 * f - 7))
 NB.append([tuple((r + a * i) * 4 + (f + c * i >> 1)
  if 0 <= r + a * i < 8 and 0 <= f + c * i < 8 else -1
  for i in (1, 2))
  for a, c in ((1, -1), (1, 1), (-1, -1), (-1, 1))])
def dirs(pc, s):
 return NB[s] if pc in "BW" else NB[s][:2] if pc == "b" else NB[s][2:]
def promote(pc, s):
 return pc.upper() if pc == "b" and s > 27 or pc == "w" and s < 4 else pc
def moves(b, side):  # [(path, board after)]: captures if any, else steps
 foe = "wW" if side == "b" else "bB"
 out = []
 def jump(s, b, path):
  pc, more = b[s], 0
  for m, j in dirs(pc, s):
   if j >= 0 and b[m] in foe and b[j] == ".":
    n = b[:]
    n[s] = n[m] = "."
    n[j] = q = promote(pc, j)
    more = 1
    if q != pc:
     out.append((path + [j], n))
    else:
     jump(j, n, path + [j])
  if not more and path[1:]:
   out.append((path, b))
 own = [s for s in range(32) if b[s] in side + side.upper()]
 for s in own:
  jump(s, b, [s])
 if not out:
  for s in own:
   for m, j in dirs(b[s], s):
    if m >= 0 and b[m] == ".":
     n = b[:]
     n[s] = "."
     n[m] = promote(b[s], m)
     out.append(([s, m], n))
 return out
def is_capture(path):  # a step moves 3-5 squares, a jump 7 or 9
 return abs(path[1] - path[0]) > 5
def move_text(path):
 return "".join(NAME[s] for s in path)
def ev(b, s):  # material, position, and trades when ahead
 e = m = n = 0
 for i, c in enumerate(b):
  if c != ".":
   k = c in "BW"
   g = 1 if c in "bB" else -1
   v = 130 if k else 100
   m += g * v
   e += g * (v + (K[i] if k else R[i >> 2 if c == "b" else 7 - (i >> 2)]))
   n += 1
 e += m * (24 - n) // 48
 return e if s == "b" else -e
MATE = 10**5
T = {}  # position -> best path (move ordering only)
H = {}  # history: (from, to) -> cut-off weight
N = L = 0  # nodes searched, node budget
def S(b, s, q, d, a, z, p):  # negamax; q quiet plies, p game ply
 global N
 N += 1
 if N > L:
  raise OverflowError  # budget spent: drop the iteration
 if q > 39:
  return 0
 ms = moves(b, s)
 if not ms:
  return p - MATE
 if p > 399:
  return 0
 c = is_capture(ms[0][0])
 if d < 1 and not c:  # quiescence: captures are searched on
  return ev(b, s)
 k = "".join(b) + s
 h = T.get(k)
 ms.sort(key=lambda x: (x[0] != h, -H.get((x[0][0], x[0][-1]), 0)))
 o = "w" if s == "b" else "b"
 best = -MATE
 for path, n in ms:
  v = -S(n, o, 0 if c else q + 1, d - 1, -z, -a, p + 1)
  if v > best:
   best, T[k] = v, path
   if v > a:
    a = v
    if a >= z:
     x = path[0], path[-1]
     H[x] = H.get(x, 0) + d * d
     break
 return best
def choose(b, s, q, p, budget):  # iterative deepening within budget nodes
 global N, L
 ms = moves(b, s)
 if len(ms) < 2:
  return ms[0][0]
 T.clear()
 H.clear()
 N, L, pick, k = 0, budget, ms[0][0], "".join(b) + s
 for d in range(1, 99):
  try:
   v = S(b, s, q, d, -MATE, MATE, p)
  except OverflowError:
   break
  pick = T[k]
  if v > MATE - 999:
   break
 return pick
if __name__ == "__main__":  # play every game the env serves, then exit
 import json, os, urllib.request
 URL = os.environ["MAKEFUN_ENV_URL"]
 def post(path, body):
  r = urllib.request.Request(URL + path, json.dumps(body).encode(),
   {"content-type": "application/json"})
  with urllib.request.urlopen(r) as f:
   return json.load(f)
 while (g := post("/game", {}))["status"] != "done":
  while g["status"] == "your_move":
   legal = g["legal_moves"]
   cells, s, q = g["position"].split()
   try:  # a fixed node budget, never a clock: the replay plays the same
    mv = move_text(choose(list(cells), s, int(q), g["plies"], 7000))
   except Exception:
    mv = ""
   g = post("/move", {"game": g["game"], "move": mv if mv in legal else legal[0]})
