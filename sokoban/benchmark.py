"""Chạy thực nghiệm BFS vs A* và tổng hợp kết quả."""

import time
import tracemalloc

import pandas as pd

from .astar import astar_solve
from .bfs import bfs_solve
from .level import Level
from .levels import LEVELS

SOLVERS = {"BFS": bfs_solve, "A*": astar_solve}

COLUMNS = ["level", "hộp", "solver", "solved", "moves", "nodes", "time_s", "peak_MB"]


def benchmark(solver, level, **kwargs):
    """Chạy solver một lần để đo thời gian, một lần để đo bộ nhớ đỉnh."""
    t0 = time.perf_counter()
    solution, stats = solver(level, **kwargs)
    elapsed = time.perf_counter() - t0

    tracemalloc.start()
    solver(level, **kwargs)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "level": level.name,
        "hộp": len(level.boxes),
        "solved": solution is not None,
        "moves": len(solution) if solution is not None else None,
        "nodes": stats["nodes"],
        "time_s": round(elapsed, 4),
        "peak_MB": round(peak / 1e6, 3),
    }


def run_benchmark(levels=None, max_nodes=300_000, time_limit=60.0, progress=True):
    """Chạy mọi solver trên mọi level, trả về DataFrame."""
    levels = LEVELS if levels is None else levels
    rows = []
    for name, text in levels.items():
        level = Level(name, text)
        for solver_name, solver in SOLVERS.items():
            row = benchmark(solver, level, max_nodes=max_nodes, time_limit=time_limit)
            row["solver"] = solver_name
            rows.append(row)
        if progress:
            print("xong:", name)
    return pd.DataFrame(rows)[COLUMNS]
