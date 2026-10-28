# Sokoban: đánh giá BFS và A*

Đồ án môn Trí tuệ nhân tạo — so sánh BFS và A* khi giải Sokoban.

## Cấu trúc

```
sokoban/
  level.py      # biểu diễn bàn cờ, sinh trạng thái kế
  bfs.py        # BFS
  heuristic.py  # heuristic (Manhattan / matching) và phát hiện ô chết
  astar.py      # A*
  levels.py     # bộ 11 level thử nghiệm
  benchmark.py  # chạy thực nghiệm, đo node/thời gian/bộ nhớ
run_benchmark.py  # chạy benchmark, xuất results.csv
Project report N07.ipynb  # báo cáo
```

## Chạy

```bash
python3 -m pip install -r requirements.txt
python3 run_benchmark.py
```

Kết quả in ra bảng so sánh và lưu vào `results.csv`.

## Định dạng level

| Ký tự | Ý nghĩa |
|-------|---------|
| `#` | Tường |
| ` ` | Sàn trống |
| `.` | Ô đích |
| `$` | Hộp |
| `*` | Hộp trên đích |
| `@` | Người chơi |
| `+` | Người chơi trên đích |
