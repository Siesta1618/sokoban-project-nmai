"""Tìm kiếm theo chiều rộng (BFS) cho Sokoban."""

from collections import deque
import time

from .level import Level


def reconstruct(parent, action, state):
    """Truy vết lời giải từ trạng thái đích về trạng thái đầu."""
    moves = []
    while parent[state] is not None:
        moves.append(action[state])
        state = parent[state]
    return "".join(reversed(moves))


def bfs_solve(level: Level, max_nodes=300_000, time_limit=60.0):
    """Trả về (lời giải, thống kê); lời giải = None nếu vượt giới hạn."""
    start = (level.player, level.boxes)
    stats = {"nodes": 0, "max_frontier": 0, "time": 0.0}
    t0 = time.perf_counter()
    if level.is_goal(level.boxes):
        stats["time"] = time.perf_counter() - t0
        return "", stats

    frontier = deque([start])
    parent, action = {start: None}, {}
    while frontier:
        if stats["nodes"] >= max_nodes or time.perf_counter() - t0 > time_limit:
            break
        player, boxes = frontier.popleft()
        stats["nodes"] += 1
        for mv, (p2, b2) in level.successors(player, boxes):
            ns = (p2, b2)
            if ns in parent:                  # trạng thái đã thăm
                continue
            parent[ns] = (player, boxes)
            action[ns] = mv
            if level.is_goal(b2):
                stats["time"] = time.perf_counter() - t0
                return reconstruct(parent, action, ns), stats
            frontier.append(ns)
        stats["max_frontier"] = max(stats["max_frontier"], len(frontier))
    stats["time"] = time.perf_counter() - t0
    return None, stats
