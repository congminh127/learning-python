# Hệ thống Quản lý và Phân tích Điểm THPT

 Ứng dụng desktop viết bằng Python và PyQt6 giúp giáo viên quản lý bảng điểm đa học kỳ từ Excel sang JSON, thống kê phổ điểm và dự báo xu hướng học lực bằng học máy.

## Chức năng chính

- **Phân quyền tài khoản (`accounts.json`):**
  - **Giáo viên (`teacher`):** Quản lý toàn bộ danh sách điểm (thêm, sửa, xóa), nhập/xuất file Excel, xem thống kê lớp và chạy mô hình dự báo.
  - **Học sinh (`student`):** Tra cứu điểm cá nhân qua các học kỳ, xem biểu đồ tiến độ và gợi ý cải thiện điểm (không xem được dữ liệu của học sinh khác).
- **Xử lý dữ liệu Excel - JSON (`student_score.json`):**
  - Import trực tiếp file bảng điểm `.xls` / `.xlsx`, tự động lưu vào JSON theo từng học kỳ mà không ghi đè dữ liệu cũ, đồng thời tự tạo tài khoản mặc định cho học sinh.
- **Quy tắc tính điểm và xét học lực:**
  - Tính điểm trung bình (ĐTB) dựa trên 8 môn văn hóa: `Toán`, `Vật lí`, `Hóa học`, `Sinh học`, `Tin học`, `Ngữ văn`, `Lịch sử`, `Ngoại ngữ`.
  - Xét điều kiện qua học kỳ dựa trên 2 môn đánh giá: `Giáo dục thể chất` (đạt mức `D`) và `Giáo dục quốc phòng và an ninh`.
- **Trực quan hóa và Học máy:**
  - Vẽ biểu đồ phân phối điểm và xu hướng qua các kỳ bằng `matplotlib`.
  - Dự báo sớm nguy cơ giảm sút học lực bằng `scikit-learn`.

## Cấu trúc thư mục

```text
self_project/
├── dataset/
│   ├── accounts.json
│   └── student_score.json
├── models/
├── storage/
├── ui/
├── main.py
├── requirements.txt
└── README.md
xin gửi lời chào thân hữu!