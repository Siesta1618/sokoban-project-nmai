"""Biểu diễn bàn cờ và sinh trạng thái kế cho Sokoban."""

from pathlib import Path

# Ký hiệu: # tường | . đích | $ hộp | * hộp trên đích | @ người chơi | + người chơi trên đích
DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


class Level:
    """Bàn cờ Sokoban đọc từ văn bản."""

    def __init__(self, name, text):
        self.name = name
        lines = text.strip("\n").split("\n")
        self.height = len(lines)
        self.width = max(len(line) for line in lines)
        self.walls, self.goals = set(), set()
        boxes, self.player = set(), None
        for r, line in enumerate(lines):
            for c, ch in enumerate(line):
                if ch == "#":
                    self.walls.add((r, c))
                if ch in ".*+":
                    self.goals.add((r, c))
                if ch in "$*":
                    boxes.add((r, c))
                if ch in "@+":
                    self.player = (r, c)
        self.boxes = frozenset(boxes)
        assert self.player is not None, "Level thiếu người chơi (@)"

    def is_goal(self, boxes):
        """Mọi hộp đều nằm trên ô đích."""
        return set(boxes) <= self.goals

    def successors(self, player, boxes):
        """Sinh cặp (hành động, trạng thái kế) cho 4 hướng."""
        for mv, (dr, dc) in DIRS.items():
            r, c = player[0] + dr, player[1] + dc
            if (r, c) in self.walls:
                continue
            if (r, c) in boxes:                   # phía trước là hộp -> đẩy
                br, bc = r + dr, c + dc
                if (br, bc) in self.walls or (br, bc) in boxes:
                    continue                      # ô sau hộp không trống
                yield mv, ((r, c), frozenset(boxes - {(r, c)} | {(br, bc)}))
            else:                                 # ô trống -> đi bộ
                yield mv, ((r, c), boxes)

    def render(self, player, boxes):
        """Vẽ bàn cờ tại một trạng thái."""
        rows = []
        for r in range(self.height):
            row = []
            for c in range(self.width):
                p = (r, c)
                if p in self.walls:
                    ch = "#"
                elif p in boxes:
                    ch = "*" if p in self.goals else "$"
                elif p == player:
                    ch = "+" if p in self.goals else "@"
                elif p in self.goals:
                    ch = "."
                else:
                    ch = " "
                row.append(ch)
            rows.append("".join(row))
        return "\n".join(rows)


def load_level(path):
    """Đọc một level từ file văn bản (tên level lấy theo tên file)."""
    path = Path(path)
    return Level(path.stem, path.read_text(encoding="utf-8"))
