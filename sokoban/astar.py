"""Thuật toán A* cho Sokoban."""

import heapq
import itertools
import time

from .bfs import reconstruct
from .heuristic import compute_dead_squares, make_heuristic


def astar_solve(level, variant="matching", max_nodes=300_000, time_limit=60.0):
    """variant: "matching" (gán hộp-đích tối ưu) hoặc "manhattan"."""
    stats = {"nodes": 0, "max_frontier": 0, "time": 0.0}
    t0 = time.perf_counter()
    dead = compute_dead_squares(level)
    if any(b in dead for b in level.boxes):       # hộp đã ở ô chết
        stats["time"] = time.perf_counter() - t0
        return None, stats
    h = make_heuristic(level, variant)
    start = (level.player, level.boxes)
    if level.is_goal(level.boxes):
        stats["time"] = time.perf_counter() - t0
        return "", stats

    g = {start: 0}
    parent, action = {start: None}, {}
    counter = itertools.count()
    heap = [(h(level.boxes), 0, next(counter), start)]
    closed = set()
    while heap:
        if stats["nodes"] >= max_nodes or time.perf_counter() - t0 > time_limit:
            break
        _, neg_g, _, state = heapq.heappop(heap)
        if state in closed:
            continue
        closed.add(state)
        stats["nodes"] += 1
        player, boxes = state
        for mv, (p2, b2) in level.successors(player, boxes):
            if b2 != boxes:                    # có hộp bị đẩy -> kiểm tra ô chết
                pushed = next(iter(b2 - boxes))
                if pushed in dead:
                    continue
            ng = g[state] + 1
            ns = (p2, b2)
            if ng >= g.get(ns, float("inf")):
                continue
            g[ns] = ng
            parent[ns] = state
            action[ns] = mv
            if level.is_goal(b2):
                stats["time"] = time.perf_counter() - t0
                return reconstruct(parent, action, ns), stats
            hn = h(b2)
            if hn == float("inf"):
                continue
            # hàng đợi ưu tiên; khi f bằng nhau thì ưu tiên g lớn (đi sâu hơn)
            heapq.heappush(heap, (ng + hn, -ng, next(counter), ns))
        stats["max_frontier"] = max(stats["max_frontier"], len(heap))
    stats["time"] = time.perf_counter() - t0
    return None, stats
