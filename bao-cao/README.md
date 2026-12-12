# Báo cáo LaTeX — Nhóm N07

Báo cáo project Sokoban, 4 trang PDF (đã gồm trang bìa), biên dịch bằng `tectonic`.

## Cấu trúc

```text
bao-cao/
├── main.tex              # preamble, bìa, input các mục
├── sections/
│   ├── 01-gioi-thieu.tex
│   ├── 02-phuong-phap.tex
│   ├── 03-cai-dat.tex
│   ├── 04-thuc-nghiem.tex
│   └── 05-ket-luan.tex
├── figures/
│   ├── hust-logo.pdf     # logo HUST (lấy từ bao-cao-oop)
│   └── ket-qua.png       # biểu đồ kết quả lấy từ notebook
├── Makefile
└── main.pdf
```

## Biên dịch

```bash
cd bao-cao
tectonic -X compile main.tex
# hoặc
make
```

Yêu cầu: `tectonic` và bộ font Liberation Serif/Sans/Mono.

## Lưu ý

- Nếu chạy lại notebook và số liệu thay đổi, cập nhật Bảng 3 trong `sections/04-thuc-nghiem.tex` và thay `figures/ket-qua.png`.
