# Tài liệu hàm và biến: `Project-report-Gxx.ipynb`

Ghi chú các thư viện, hằng số, kiểu dữ liệu, hàm và biến dùng trong notebook, sắp theo thứ tự xuất hiện. Cột **Mục** là số mục trong notebook.

## 1. Quy ước dữ liệu chung

| Khái niệm | Dạng | Ví dụ / ghi chú |
|---|---|---|
| Tọa độ ô | `(hàng, cột)` | Gốc `(0, 0)` ở góc trên bên trái |
| Trạng thái (`state`) | `(player, boxes)` | `player`: tọa độ người chơi; `boxes`: `frozenset` tọa độ thùng. Bất biến nên dùng làm khóa trong `set`/`dict` được |
| Hành động (`action`) | `"U"`, `"D"`, `"L"`, `"R"` | Lên, xuống, trái, phải |
| Lời giải (`path`) | chuỗi hành động | Ví dụ `"RRUL"`; `None` nếu không tìm được; `""` nếu level đã thắng sẵn |
| Chi phí | số nguyên | Đi 1 bước = 1, đẩy thùng 1 bước = `PUSH_COST` = 2 |
| Level dạng chữ (XSB) | chuỗi nhiều dòng | `#` tường, ` ` sàn, `.` đích, `$` thùng, `*` thùng trên đích, `@` người chơi, `+` người chơi trên đích |

## 2. Thư viện (mục 3.1)

| Import | Dùng để |
|---|---|
| `collections.deque` | Hàng đợi FIFO của BFS |
| `collections.Counter` | Đếm số lần người chơi đi qua mỗi ô (`visit_counts`) |
| `dataclasses.dataclass` | Khai báo lớp `Level` bất biến |
| `heapq.heappop`, `heapq.heappush` | Hàng đợi ưu tiên của UCS và A* |
| `io.BytesIO` | Bộ đệm để xuất hình ra PNG (`fig_png`) |
| `pathlib.Path` | Tạo thư mục và ghi file ảnh level |
| `time` | Đo thời gian chạy và giới hạn thời gian (`time.perf_counter`) |
| `ipywidgets as widgets` | Giao diện chơi: nút bấm, dropdown, ảnh bàn cờ |
| `pandas as pd` | Bảng thống kê level và bảng kết quả thực nghiệm |
| `IPython.display.Image`, `display` | Hiển thị ảnh PNG và widget trong notebook |
| `matplotlib.figure.Figure` | Tạo hình mà không cần `pyplot` |
| `matplotlib.patches.Circle`, `Rectangle` | Vẽ ô, đích, thùng, người chơi |
| `matplotlib.colors.LinearSegmentedColormap`, `LogNorm` | Thang màu và chuẩn hóa log cho bảng nhiệt chi phí và bản đồ đường đi |
| `matplotlib.cm.ScalarMappable` | Tạo thanh màu (colorbar) cho bản đồ đường đi |

## 3. Dữ liệu level (mục 3.2)

| Tên | Kiểu | Mô tả |
|---|---|---|
| `LEVELS` | `dict[str, str]` | Tên level → chuỗi XSB. Gồm `tutorial` (1 thùng) và 8 level Microban: `mb_01`, `mb_02`, `mb_04`, `mb_05`, `mb_11`, `mb_17`, `mb_50`, `mb_52` |

## 4. Game engine (mục 3.3)

### Hằng số

| Tên | Giá trị | Mô tả |
|---|---|---|
| `MOVES` | `{"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}` | Độ dời `(dr, dc)` của từng hành động |
| `PUSH_COST` | `2` | Chi phí một lần đẩy thùng (đi bộ tốn 1) |

### Lớp `Level`

`@dataclass(frozen=True)`: phần tĩnh của màn chơi, không đổi trong lúc chơi.

| Thuộc tính | Kiểu | Mô tả |
|---|---|---|
| `walls` | `frozenset` | Tọa độ các ô tường |
| `goals` | `frozenset` | Tọa độ các ô đích |
| `start` | `tuple` | Trạng thái ban đầu `(player, boxes)` |

### Hàm

| Hàm | Tham số | Trả về | Mô tả |
|---|---|---|---|
| `parse_level(text)` | `text`: chuỗi XSB | `Level` | Đọc từng ký tự, tách tường, đích, thùng và vị trí người chơi |
| `step(level, state, action)` | level, trạng thái hiện tại, hành động | `(state_mới, pushed)` hoặc `None` | Thực hiện một nước đi. `None` nếu đi vào tường hoặc đẩy thùng vào tường/thùng khác. `pushed = True` nếu nước đi có đẩy thùng. Đây là **hàm luật chơi duy nhất**, mọi phần khác đều gọi nó |
| `is_win(level, state)` | level, trạng thái | `bool` | `True` khi mọi ô đích đều có thùng (`goals <= boxes`) |
| `replay(level, moves)` | level, chuỗi hành động | `(states, pushes, cost)` | Phát lại lời giải từ trạng thái đầu; báo lỗi `AssertionError` nếu có nước đi sai hoặc cuối cùng chưa thắng. `states` là danh sách mọi trạng thái đi qua |

Cell kiểm thử ngay sau đó dùng các biến tạm `level`, `state`, `pushed` và `assert` để kiểm tra: đi vào tường bị chặn, đẩy thùng đúng, `replay` đếm đúng số lần đẩy.

## 5. Hiển thị (mục 3.4)

### Hằng số màu bàn cờ

| Tên | Màu | Dùng cho |
|---|---|---|
| `WALL` | `#3f3f46` | Tường |
| `FLOOR` | `#fafaf5` | Sàn |
| `GOAL` | `#f59e0b` | Chấm đích |
| `BOX` | `#b45309` | Thùng chưa vào đích |
| `BOX_DONE` | `#16a34a` | Thùng đã nằm trên đích |
| `PLAYER` | `#2563eb` | Người chơi |

### Hàm

| Hàm | Tham số | Trả về | Mô tả |
|---|---|---|---|
| `level_bounds(level, state)` | level, trạng thái | `(height, width)` | Kích thước bàn cờ, tính từ ô xa nhất của tường, đích, thùng và người chơi |
| `floor_cells(level)` | level | `frozenset` | Các ô sàn **bên trong tường**: loang (DFS bằng ngăn xếp) từ vị trí xuất phát của người chơi, bỏ qua thùng. Dùng để chỉ tô sàn bên trong và đếm số ô sàn |
| `draw_level(level, state=None, ax=None)` | level; trạng thái (mặc định `level.start`); trục vẽ có sẵn (nếu không có thì tạo `Figure` mới) | `Figure` | Vẽ bàn cờ. Thứ tự lớp (`zorder`): tường/sàn 1, lớp phủ 2 (để trống cho bản đồ đường đi), đích/thùng 3, người chơi 4 |
| `fig_png(fig, dpi=110)` | hình matplotlib, độ phân giải | `bytes` | Xuất hình ra PNG trong bộ nhớ, dùng cho `Image` và `widgets.Image` |
| `show_levels()` | không | không | Vẽ toàn bộ `LEVELS` thành lưới 3 cột và hiển thị |
| `save_level_images(folder="outputs/levels")` | thư mục lưu | không | Lưu ảnh PNG từng level vào thư mục (tự tạo nếu chưa có) |

## 6. Giao diện chơi (mục 3.5)

### `play_ui(initial="tutorial")`

Hiển thị giao diện chơi tay: chọn level, 4 nút mũi tên, Undo, Reset, bàn cờ và dòng trạng thái.

Biến bên trong:

| Tên | Kiểu | Mô tả |
|---|---|---|
| `level_picker` | `widgets.Dropdown` | Chọn level; đổi giá trị thì gọi `load` |
| `board` | `widgets.Image` | Ảnh PNG bàn cờ |
| `status` | `widgets.HTML` | Dòng "x bước · y lần đẩy", thêm "Đã thắng" khi thắng |
| `game` | `dict` | Trạng thái ván chơi: `level`, `state`, `history` (danh sách `(state, pushes)` để Undo), `pushes` |
| `up`, `down`, `left`, `right` | `widgets.Button` | Nút mũi tên |
| `pad` | `widgets.Label` | Ô trống để xếp nút thành hình chữ thập |
| `controls` | `widgets.GridBox` | Lưới 3 cột chứa các nút mũi tên |
| `undo_button`, `reset_button` | `widgets.Button` | Nút Undo và Reset |

Hàm con:

| Hàm con | Mô tả |
|---|---|
| `refresh()` | Vẽ lại bàn cờ và cập nhật dòng trạng thái |
| `load(name)` | Nạp level theo tên, xóa lịch sử, rồi `refresh()` |
| `move(action)` | Gọi `step`; nếu hợp lệ thì lưu lịch sử, cập nhật trạng thái và số lần đẩy |
| `undo(_=None)` | Lấy lại trạng thái trước đó từ `history` |
| `reset(_=None)` | Nạp lại level đang chọn |
| `arrow(action, label)` | Tạo một nút mũi tên gắn với `move(action)` |

## 7. Giao thức solver ↔ game (mục 3.6)

Mọi thuật toán có chung chữ ký: `solver(level, time_limit=None) -> (path, expanded)`.

| Hàm | Tham số | Trả về | Mô tả |
|---|---|---|---|
| `run(level, solver, time_limit=None)` | level, hàm thuật toán, giới hạn giây | `dict` | Gọi thuật toán, đo thời gian, rồi dùng `replay` kiểm tra lời giải. Các khóa: `path`, `expanded`, `time`, `solved`, `moves`, `pushes`, `cost` (3 khóa cuối là `None` nếu không giải được) |

## 8. Thuật toán tìm kiếm (mục 3.7, 3.8, 4.1, 4.2)

Cả 4 hàm đều là tìm kiếm trên đồ thị (không duyệt lại trạng thái đã gặp), trả `(path, expanded)`, và trả `(None, expanded)` khi hết giờ hoặc duyệt hết mà không thấy lời giải.

| Hàm | Mục | Frontier | Thứ tự thử hành động | Tối ưu theo |
|---|---|---|---|---|
| `bfs(level, time_limit=None)` | 3.7 | `deque` FIFO | `UDLR` | Số bước |
| `dfs(level, time_limit=None)` | 3.8 | `list` dùng như ngăn xếp LIFO | `RLDU` (đảo ngược để khi lấy ra từ ngăn xếp thì thử `U` trước) | Không tối ưu |
| `ucs(level, time_limit=None)` | 4.1 | heap theo `g` | `UDLR` | Chi phí |
| `astar(level, time_limit=None)` | 4.2 | heap theo `f = g + h` | `UDLR` | Chi phí (vì `h` admissible) |
| `heuristic(level, state)` | 4.2 | | | Trả về `PUSH_COST × Σ` khoảng cách Manhattan từ mỗi thùng tới đích gần nhất. Không vượt quá chi phí thật |

Biến cục bộ dùng chung trong các thuật toán:

| Tên | Có trong | Mô tả |
|---|---|---|
| `deadline` | cả 4 | Mốc `perf_counter()` phải dừng; `None` nếu không giới hạn thời gian |
| `start` | cả 4 | `level.start` |
| `frontier` / `stack` | cả 4 | Các trạng thái chờ duyệt, kèm chuỗi đường đi tới đó |
| `seen` | BFS, DFS | `set` trạng thái đã gặp; đánh dấu ngay khi thêm vào frontier |
| `best` | UCS, A* | `dict` trạng thái → chi phí `g` nhỏ nhất đã biết. Phần tử lấy ra mà `g > best[state]` là bản cũ, bỏ qua |
| `counter` | UCS, A* | Số thứ tự tăng dần, dùng để phá hòa trong heap (tránh so sánh hai trạng thái với nhau) và giúp kết quả lặp lại được giữa các lần chạy |
| `expanded` | cả 4 | Số node đã mở rộng (đã lấy ra và sinh con) |
| `g`, `new_g` | UCS, A* | Chi phí đã đi tới trạng thái hiện tại / trạng thái con |
| `nxt`, `pushed` | UCS, A* | Trạng thái con và cờ có đẩy thùng, lấy từ `step` |

Phần tử trong heap:
- UCS: `(g, counter, state, path)`
- A*: `(f, g, counter, state, path)`

Cell chạy thử sau DFS lặp qua `tutorial`, `mb_01`, `mb_02` với `[("BFS", bfs), ("DFS", dfs)]` và in số bước, số lần đẩy, số node, thời gian.

## 9. Dữ liệu thực nghiệm (mục 4, "Chi tiết phương pháp, dữ liệu")

| Tên | Kiểu | Mô tả |
|---|---|---|
| `level_stats(name, text)` | hàm → `dict` | Thống kê một level: `Level`, `Kích thước`, `Số thùng`, `Số ô sàn` (từ `floor_cells`), `Thùng đã ở đích` |
| `EXPERIMENT_LEVELS` | `list[str]` | 8 level dùng cho thực nghiệm (mọi level trừ `tutorial`) |

## 10. Thực nghiệm (mục 4.3)

### Chạy thuật toán

| Tên | Kiểu | Mô tả |
|---|---|---|
| `TIME_LIMIT` | `int` = 10 | Giới hạn giây cho mỗi lần giải |
| `solvers` | `list[(str, hàm)]` | `[("BFS", bfs), ("DFS", dfs), ("UCS", ucs), ("A*", astar)]` |
| `rows` | `list[dict]` | Mỗi phần tử là kết quả một cặp (level, thuật toán) |
| `paths` | `dict` | `(level, thuật toán)` → chuỗi lời giải; dùng cho hình đường đi |
| `results` | `DataFrame` | Bảng kết quả, cột: `level`, `algorithm`, `solved`, `moves`, `pushes`, `cost`, `expanded`, `time` (làm tròn 3 chữ số) |

### Bảng tóm tắt

| Tên | Kiểu | Mô tả |
|---|---|---|
| `summary` | `DataFrame` | Theo thuật toán: `solved` (số level giải được), `avg_moves`, `avg_cost`, `avg_expanded`, `avg_time`, `us_per_node` |
| `totals` | `DataFrame` | Tổng `time` và `expanded` theo thuật toán, dùng để tính `us_per_node` |
| `us_per_node` | cột | Micro giây trung bình cho mỗi node (tổng thời gian / tổng node × 10⁶). Cho thấy A* tốn thêm thời gian tính heuristic |

### Biểu đồ so sánh

| Tên | Kiểu | Mô tả |
|---|---|---|
| `ALGOS` | `list[str]` | Thứ tự cố định `["BFS", "DFS", "UCS", "A*"]` cho cột, hàng và màu |
| `COLORS` | `dict` | Thuật toán → màu (BFS xanh dương, DFS cam, UCS xanh ngọc, A* vàng) |
| `INK`, `MUTED` | `str` | Màu chữ chính và chữ phụ |
| `by_level(metric)` | hàm → `DataFrame` | Bảng pivot: hàng = level (theo `EXPERIMENT_LEVELS`), cột = thuật toán (theo `ALGOS`), giá trị = `metric` |
| `cost` | `DataFrame` | Chi phí lời giải, hàng = thuật toán, cột = level |
| `ratio` | `DataFrame` | `cost / cost.loc["UCS"]`: số lần so với chi phí tối ưu (UCS luôn tối ưu) |
| `cmap`, `norm` | thang màu, `LogNorm` | Màu bảng nhiệt chi phí: xám = tối ưu, càng cam đậm càng xa tối ưu |
| `k`, `label` | biến vòng lặp | Tỉ lệ của một ô và chữ ghi trong ô (`chi phí` và `×k` nếu không tối ưu) |

Hình gồm 3 ô: số node mở rộng (cột, thang log), thời gian chạy (cột, thang log), bảng nhiệt chi phí.

### Đường đi của người chơi trên `mb_05`

| Tên | Kiểu | Mô tả |
|---|---|---|
| `visit_counts(level, path)` | hàm → `Counter` | Phát lại lời giải bằng `replay`, đếm số lần người chơi đứng ở mỗi ô |
| `shown` | `list[str]` | Các thuật toán được vẽ: `["BFS", "DFS", "A*"]` |
| `counts` | `dict` | Thuật toán → `Counter` số lần đi qua ô |
| `cmap`, `norm` | thang màu, `LogNorm` | Màu xanh từ nhạt đến đậm theo số lần đi qua (thang log), dùng chung cho cả 3 hình |
| `row` | `Series` | Dòng kết quả của thuật toán đó trong `results`, dùng để ghi tiêu đề |
| `colorbar` | thanh màu | Chú thích thang màu |

## 11. Biến dùng lại nhiều lần

Một số tên được gán lại ở nhiều cell. Chạy notebook từ trên xuống thì không sao, nhưng nếu chạy lẻ từng cell thì cần lưu ý:

| Tên | Các nơi gán |
|---|---|
| `level`, `state`, `pushed` | Cell kiểm thử engine; `level` còn được gán lại ở cell chạy thử BFS/DFS, cell thực nghiệm và cell đường đi `mb_05` |
| `name`, `algo`, `solver`, `result` | Biến vòng lặp ở cell chạy thử BFS/DFS và cell thực nghiệm; `name = "mb_05"` ở cell đường đi |
| `fig`, `axes`, `ax` | Mỗi cell vẽ hình |
| `cmap`, `norm` | Bảng nhiệt chi phí, sau đó bị gán lại ở hình đường đi |
