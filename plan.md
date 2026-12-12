# Kế hoạch: chuyển `sokoban_ai.ipynb` sang khung `Project-report-Nxx.ipynb`

## Mục tiêu

- Giữ **nguyên toàn bộ code và output** của `sokoban_ai.ipynb` (46 cell), chỉ sắp xếp lại và viết lại phần markdown cho khớp 4 phần của mẫu báo cáo.
- Notebook mới vẫn phải **Run All từ trên xuống không lỗi**: cell nào định nghĩa hàm/lớp thì phải nằm trước cell dùng nó.
- Các thông tin chưa có (tên nhóm, thành viên, phân công) để dạng `TODO` cho nhóm tự điền.

## Ý tưởng chia nội dung

Mẫu có **hai** chỗ "Chương trình" (giữa kỳ W8 và cuối kỳ W15). Lịch sử git cũng chia đúng hai giai đoạn:

- `996a924 Add Sokoban game board notebook` → **giữa kỳ**: game chạy được, người chơi thật, giao thức cho AI.
- `9202b37 Add AI agents, search algorithms and experiments` → **cuối kỳ**: thuật toán tìm kiếm, agent, thực nghiệm.

Vì vậy code §1–§6 cũ đặt ở **Phần 3**, code §7–§10 cũ đặt ở **Phần 4**. Không lặp code hai lần.

## Bảng ánh xạ cell cũ → vị trí mới

| Cell cũ | Nội dung | Vị trí mới |
|---|---|---|
| 0 (phần mục tiêu, luật chơi) | Giới thiệu Sokoban | 2. Bài toán |
| 0 (bảng State/Action/...) | Mô hình hóa bài toán tìm kiếm | 2. Bài toán |
| 0 (mục lục §1–§10) | Mục lục cũ | Bỏ, thay bằng mục lục theo 4 phần |
| 1–2 | Cài đặt & import | 3. Chương trình, mục 3.1 |
| 3–4 | Level XSB | 3. Chương trình, mục 3.2 |
| 5–8 | Engine + kiểm thử | 3. Chương trình, mục 3.3 |
| 9–16 | Hiển thị, ví dụ lời giải viết tay | 3. Chương trình, mục 3.4 |
| 17–19 | Người chơi thật (widget) | 3. Chương trình, mục 3.5 |
| 20–21 | Giao thức `GameServer`/`Agent` | 3. Chương trình, mục 3.6 |
| 22 | Lý thuyết: chi phí, BFS/DFS/UCS/A*, heuristic, ô chết | 4. Chi tiết phương pháp |
| 3 (bảng level) + mô tả bộ Microban | Mô tả dữ liệu | 4. Chi tiết phương pháp, dữ liệu (thêm bảng thống kê level) |
| 23–28 | Code tìm kiếm, ô chết, chạy thử | 4. Chương trình, mục 4.1 |
| 29–30 | `SearchAgent`, `RandomAgent` | 4. Chương trình, mục 4.2 |
| 31–36 | Demo AI, so sánh random | 4. Chương trình, mục 4.3 |
| 37–44 | Thực nghiệm, bảng, biểu đồ, cắt nhánh | 4. Phân tích, đánh giá kết quả |
| 45 (6 nhận xét) | Nhận xét | 4. Phân tích, đánh giá kết quả |
| 45 (hướng cải tiến) | Hướng phát triển | 4. Phân tích, đánh giá (mục cuối) |

## Notebook mới dự kiến

Ký hiệu: `[md]` cell markdown, `[code]` cell code. Chữ *(viết mới)* là phần chưa có trong notebook cũ.

```
[md]  # Báo cáo Project: Sokoban + AI tìm kiếm
      Lớp TTNT-162297, Nhóm TODO
      + Mục lục ngắn theo 4 phần                                   (viết mới)

[md]  ## 1. Thông tin chung
[md]  ### Thành viên
      - TODO họ tên, MSSV
[md]  ### Lịch thực hiện
      (giữ nguyên lịch trong mẫu; có thể thêm cột "đã làm gì" mỗi mốc)   (viết mới)

[md]  ## 2. Đề xuất project (W3)
[md]  ### Bài toán
      - Mục tiêu: game Sokoban chạy trong notebook, AI "đăng nhập" và tự chơi   (từ cell 0)
      - Luật chơi                                                   (từ cell 0)
      - Mô hình hóa: bảng State / Action / Transition / Goal test   (từ cell 0)
      - Vì sao khó: không gian trạng thái lớn, deadlock không đảo ngược được   (viết mới, 2-3 câu)
[md]  ### Phương pháp dự kiến
      - Tìm kiếm mù: BFS, DFS; có chi phí: UCS; có heuristic: A*
      - Cắt nhánh deadlock bằng ô chết
      - So sánh với agent ngẫu nhiên
      - Thước đo: số bước, số lần đẩy, chi phí, số node mở rộng, thời gian
      (bản tóm tắt ngắn; chi tiết để ở Phần 4)                       (viết mới)
[md]  ### Phân công
      - TODO

[md]  ## 3. Tiến độ giữa kỳ (W8)
[md]  ### Chương trình
      Tóm tắt: đến W8 đã có game hoàn chỉnh + giao thức cho AI     (viết mới)
[md]  #### 3.1 Cài đặt & import                                     (cell 1)
[code] import ...                                                   (cell 2)
[md]  #### 3.2 Level (định dạng XSB)                                (cell 3, rút gọn)
[code] LEVEL_TEXTS = {...}                                          (cell 4)
[md]  #### 3.3 Game engine                                          (cell 5)
[code] Level, State, SokobanGame                                    (cell 6)
[md]  Kiểm thử engine                                               (cell 7)
[code] assert ...                                                   (cell 8)
[md]  #### 3.4 Hiển thị                                             (cell 9)
[code] draw_board, board_png, replay, save_gif ...                  (cell 10)
[code] show_levels()                                                (cell 11)
[md]  Ví dụ: in level, phát lại lời giải viết tay                   (cell 12)
[code] x4                                                           (cell 13-16)
[md]  #### 3.5 Người chơi thật                                      (cell 17)
[code] play()                                                       (cell 18-19)
[md]  #### 3.6 Giao thức "đăng nhập" cho AI                         (cell 20)
[code] Agent, GameServer                                            (cell 21)
[md]  ### Phân tích kết quả, vấn đề gặp phải                        (viết mới)
      - Đã xong: engine đúng luật (có test), hiển thị, GIF, widget, giao thức
      - Vấn đề: widgets.Output không chạy trên VS Code → đổi sang widgets.Image
        (đã ghi chú trong code cell 18)
      - Vấn đề: output động không lưu khi nộp → thêm save_gif
      - Vấn đề: UCS ra giống hệt BFS nếu mọi bước cùng chi phí → đặt PUSH_COST = 2
      - Kế hoạch nửa sau: cài 4 thuật toán, agent, thực nghiệm

[md]  ## 4. Cập nhật kết quả cuối kỳ (W15)
[md]  ### Chi tiết phương pháp, dữ liệu
      **Phương pháp** (nguyên cell 22):
      - Chi phí: đi = 1, đẩy = PUSH_COST = 2
      - Bảng BFS / DFS / UCS / A*: frontier, tính tối ưu
      - Heuristic Manhattan × PUSH_COST, chứng minh admissible
      - Cắt nhánh ô chết (kéo ngược từ đích)
      **Dữ liệu**:
      - 9 level: 2 tutorial, 5 Microban (David W. Skinner), medium_1, hard_1
      - Bảng thống kê: kích thước, số thùng, số ô sàn cho từng level   (viết mới, sinh bằng 1 cell code nhỏ)
[code] bảng thống kê level (pandas)                                 (viết mới, ~10 dòng)

[md]  ### Chương trình
[md]  #### 4.1 Thuật toán tìm kiếm
[code] PUSH_COST, dead_squares, heuristic                            (cell 23)
[code] SearchContext, bfs/dfs/ucs/astar, solve, SOLVERS             (cell 24)
[md]  Xem các ô chết                                                (cell 25)
[code] vẽ ô chết                                                    (cell 26)
[md]  Chạy thử 4 thuật toán                                         (cell 27)
[code]                                                              (cell 28)
[md]  #### 4.2 AI agent                                             (cell 29)
[code] SearchAgent, RandomAgent                                     (cell 30)
[md]  #### 4.3 Demo: AI đăng nhập và tự chơi                        (cell 31)
[code] server.run                                                   (cell 32)
[md] + [code] GIF ván chơi của AI                                   (cell 33-34)
[md] + [code] So sánh với RandomAgent                               (cell 35-36)

[md]  ### Phân tích, đánh giá kết quả
[md]  #### Thiết lập thực nghiệm                                    (cell 37)
[code] chạy 4 thuật toán × 9 level                                  (cell 38-39)
[md]  Bảng tóm tắt theo từng chỉ số                                 (cell 40)
[code] pivot tables                                                 (cell 41)
[code] biểu đồ so sánh                                              (cell 42)
[md]  #### Ảnh hưởng của cắt nhánh deadlock                         (cell 43)
[code]                                                              (cell 44)
[md]  #### Nhận xét                                                 (cell 45, 6 ý)
[md]  #### Hạn chế và hướng cải tiến                                (cell 45, phần cuối)
      + thêm hạn chế: hard_1 BFS/UCS chưa giải được trong 60s       (viết mới, 1-2 câu)

[md]  ### Cập nhật phân công, khối lượng công việc
      | Thành viên | Công việc | Tỷ lệ đóng góp |
      | TODO       | ...       | ...%           |
```

## Những thay đổi nhỏ đi kèm

1. **Đánh số lại**: thay mọi tham chiếu `§5`, `§6`, `§7` trong markdown và comment code (vd cell 5 nhắc "§7", cell 9 nhắc "§5", "§6") thành số mục mới (`3.5`, `3.6`, `4.1`...).
2. **Bỏ mục lục cũ** trong cell 0 (cột "Trạng thái: Xong" không còn cần).
3. **README.md**: cập nhật bảng nội dung theo 4 phần mới và tên file notebook mới.
4. Không đổi tên biến, hàm, level, không đổi tham số thực nghiệm, nên kết quả số liệu trong phần Nhận xét vẫn đúng.

## Cách thực hiện

- Viết một script Python nhỏ đọc `sokoban_ai.ipynb`, sắp lại cell theo bảng ánh xạ, chèn các cell markdown mới, rồi ghi ra notebook mới. Cách này giữ nguyên output đã chạy của các cell code.
- Sau đó **Restart & Run All** một lần để kiểm tra thứ tự cell không gây lỗi và cập nhật output.

## Cần nhóm quyết định

1. **Tên file**: ghi đè `sokoban_ai.ipynb`, hay tạo file mới (vd `Project-report-Gxx.ipynb`) và giữ bản cũ?
2. **Cách chia giữa kỳ / cuối kỳ** như trên có đúng với tiến độ thật của nhóm không? Nếu lúc W8 đã có BFS/DFS thì chuyển mục 4.1 một phần lên Phần 3.
3. **Thông tin nhóm**: số nhóm, tên + MSSV thành viên, phân công và tỷ lệ đóng góp.
4. Có giữ phần **người chơi thật (widget)** trong báo cáo không, hay đưa xuống phụ lục cho gọn?
