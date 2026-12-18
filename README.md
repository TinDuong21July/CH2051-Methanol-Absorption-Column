# Thiết kế tháp hấp thu Methanol bằng nước (CH2051 – Nhóm 9)

> **Fork from Phạm Đình Khiêm**

Báo cáo và bộ script tính toán – vẽ đồ thị – xuất file Word tự động cho bài tập extra môn **Truyền khối (CH2051)**, Khoa Kỹ thuật Hóa học, Trường Đại học Bách khoa – ĐHQG TP.HCM (Lớp A01, HK261).

## Thành viên nhóm 9

| STT | Họ và tên | MSSV |
|---|---|---|
| 1 | Dương Trung Tín | 2413499 |
| 2 | Trần Trí Khôi Nguyên | 2412382 |
| 3 | Phạm Đình Khiêm | 2411574 |
| 4 | Nguyễn Minh Nhân | 2412420 |
| 5 | Trịnh Quốc Thái | 2413137 |

**GVHD:** PGS.TS. Trần Tấn Việt

## Cấu trúc thư mục

- `Bao_cao_Nhom_9_CH2051_v2.docx` — File báo cáo Word hoàn chỉnh (Times New Roman, Heading chuẩn, Mục lục tự động, công thức OMML).
- `REPORT_FINAL.md` — Bản nguồn Markdown + LaTeX của báo cáo.
- `figures/` — 3 hình vẽ kỹ thuật 300 DPI:
  - `hinh_1_pfd.png` — Sơ đồ quy trình công nghệ (PFD).
  - `hinh_2_cau_tao_thap.png` — Mặt cắt cấu tạo tháp hấp thu T-101.
  - `hinh_3_can_bang_lam_viec.png` — Đồ thị đường cân bằng và đường làm việc ($Y$–$X$).
- `scripts/` — Pipeline Python tự động:
  - `calc.py` — Tính toán cân bằng pha, cân bằng vật chất, $N_{OG}$, chiều cao/đường kính tháp, nhiệt hấp thu, tái sinh dung môi và thủy lực GPDC; xuất `output/calc_results.json`.
  - `plots.py` — Vẽ lại 3 hình trong `figures/` từ `output/calc_results.json`.
  - `build_docx.py` — Chuyển `REPORT_FINAL.md` sang `.docx` qua `pypandoc` + `python-docx` (cần thêm `Mẫu format.pdf` nếu muốn trích lại logo BK).

## Cách chạy lại tính toán & hình vẽ

```bash
python scripts/calc.py
python scripts/plots.py
```

> Yêu cầu thư viện: `numpy`, `scipy`, `matplotlib` (và `pypandoc`, `python-docx`, `pymupdf` nếu chạy `build_docx.py`).
