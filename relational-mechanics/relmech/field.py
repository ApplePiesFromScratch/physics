"""field: one field, descended by all (HIGH NOON's DIST; REN's cost to home).

Distance to a goal is flooded out from the goal, one ring a latch: a place's reading is one more than its least
neighbour's. Every walker goes to the neighbour with the least reading. Nobody holds a map or a plan; when a wall
appears, the flood re-runs and every walker's next step changes with it.
"""
from collections import deque

def flood(W, H, walls, goal):
    INF = W * H + 1; d = [INF] * (W * H); gx, gy = goal; d[gy * W + gx] = 0; q = deque([goal]); rings = 0
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in walls and d[ny * W + nx] == INF:
                d[ny * W + nx] = d[y * W + x] + 1; q.append((nx, ny))
    return d

def descend(W, H, d, start, limit=10000):
    x, y = start; path = [start]; INF = W * H + 1
    while d[y * W + x] not in (0, INF) and len(path) < limit:
        best = min(((nx, ny) for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if 0 <= nx < W and 0 <= ny < H),
                   key=lambda p: (d[p[1] * W + p[0]], p))
        if d[best[1] * W + best[0]] >= d[y * W + x]: break
        x, y = best; path.append(best)
    return path
