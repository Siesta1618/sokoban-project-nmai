"""Heuristic và phát hiện deadlock cho A*."""

import itertools
from collections import deque

from .level import DIRS


def build_goal_distances(level):
    """Khoảng cách ngắn nhất (bỏ qua hộp) từ mỗi ô đích tới mọi ô trống."""
    dists = []
    for goal in level.goals:
        dist = {goal: 0}
        queue = deque([goal])
        while queue:
            r, c = queue.popleft()
            for dr, dc in DIRS.values():
                nr, nc = r + dr, c + dc
                if (nr, nc) in level.walls or (nr, nc) in dist:
                    continue
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
        dists.append(dist)
    return dists


def compute_dead_squares(level):
    """Các ô chết: hộp đặt vào đó không thể tới đích.
    Tìm ngược từ các ô đích bằng thao tác 'kéo'."""
    alive = set(level.goals)
    stack = list(level.goals)
    H, W = level.height, level.width
    while stack:
        r, c = stack.pop()
        for dr, dc in DIRS.values():
            br, bc = r - dr, c - dc            # hộp ở đây trước khi bị đẩy
            pr, pc = r - 2 * dr, c - 2 * dc    # người chơi đứng ở đây để đẩy
            if not (0 <= br < H and 0 <= bc < W and 0 <= pr < H and 0 <= pc < W):
                continue
            if (br, bc) in level.walls or (pr, pc) in level.walls:
                continue
            if (br, bc) in alive:
                continue
            alive.add((br, bc))
            stack.append((br, bc))
    free = {(r, c) for r in range(H) for c in range(W)} - level.walls
    return free - alive


def make_heuristic(level, variant="matching"):
    """Trả về hàm h(boxes) ước lượng số bước còn lại (admissible).

    variant = "matching": gán hộp - đích với tổng khoảng cách nhỏ nhất.
    variant = "manhattan": mỗi hộp tới ô đích gần nhất.
    """
    dist_maps = build_goal_distances(level)
    n_goals = len(dist_maps)

    def h(boxes):
        box_list = list(boxes)
        costs = []
        for b in box_list:
            row = [dm.get(b) for dm in dist_maps]
            if all(x is None for x in row):
                return float("inf")
            costs.append(row)

        if variant == "manhattan":
            return sum(min(x for x in row if x is not None) for row in costs)

        k = len(box_list)
        if k <= 6 and n_goals <= 8:
            best = None
            for perm in itertools.permutations(range(n_goals), k):
                total = 0
                for i, j in enumerate(perm):
                    if costs[i][j] is None:
                        total = None
                        break
                    total += costs[i][j]
                if total is not None and (best is None or total < best):
                    best = total
            return float(best)

        # fallback tham lam khi bàn quá lớn
        total, used = 0, set()
        for row in sorted(costs, key=lambda r: min(x for x in r if x is not None)):
            for j in sorted(range(n_goals), key=lambda j: (row[j] is None, row[j] or 0)):
                if j not in used and row[j] is not None:
                    total += row[j]
                    used.add(j)
                    break
            else:
                return float("inf")
        return total

    return h
