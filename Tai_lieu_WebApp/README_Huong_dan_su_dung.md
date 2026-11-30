# WEBAPP HÓA HỌC 10 – CHUYÊN ĐỀ 4: 5 GAME + 3 ĐỀ LUYỆN TẬP

**Tác giả giải pháp: Giáo viên Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang).**

## Cấu trúc gói bàn giao

```
WebApp_Hoa10_Chuong4_5Game_3De_LuyenTap/
├── index.html                 ← TỆP CHẠY CHÍNH, nằm ngoài thư mục tài liệu
└── Tai_lieu_WebApp/           ← TẤT CẢ tài liệu và tệp còn lại ở đây
    ├── CHUONG 4 HOA 10 - DE 1(2).docx
    ├── CHUONG 4 HOA 10 - DE 2(2).docx
    ├── CHUONG 4 HOA 10 - DE 3(2).docx
    ├── Ngan_hang_3_de_Chuong4_Hoa10.json
    ├── Ngan_hang_173_cau_Hoa10.json
    ├── Ngan_hang_Dung_Sai_Hoa10.json
    ├── Huong_dan_giao_vien_3_de.md
    ├── Danh_sach_hieu_dinh_va_cau_can_ra_soat.md
    ├── server_local.py
    └── ...các tài liệu nguồn, sơ đồ tư duy, ảnh giao diện khác
```

## Khởi động

Mở tệp **index.html** (ngay thư mục ngoài cùng) bằng Google Chrome hoặc Microsoft Edge. File đã đóng gói nội dung, CSS, JavaScript và hình sơ đồ tư duy vào trong một tệp; có thể sử dụng phần học, trò chơi và đề luyện tập mà không cần Internet. Không phải chạy hay mở các file DOCX/JSON riêng để làm bài.

## Làm ba đề ôn tập trực tiếp

1. Vào **Hồ sơ học sinh** → nhập đầy đủ họ tên, lớp → lưu. Trên máy dùng chung, từng học sinh đổi hồ sơ trước khi làm.
2. Ở thanh trái chọn **📋 3 đề theo tài liệu** (khác với mục **Thi thử** ngẫu nhiên đã có trước).
3. Chọn **Đề số 1**, **Đề số 2** hoặc **Đề số 3**. Mỗi đề theo đúng cấu trúc ba phần của Word gốc và có đồng hồ 50 phút.
4. **Phần I:** chọn một đáp án A/B/C/D; **Phần II:** đánh dấu Đúng hoặc Sai cho từng nhận định a–d; **Phần III:** nhập kết quả số, hỗ trợ dấu phẩy hoặc dấu chấm.
5. Dùng thanh số câu để xem lại, chuyển trước/sau hoặc **Lưu tạm & về danh sách**. Bài làm lưu tạm vào trình duyệt; khi quay lại bằng cùng hồ sơ có thể tiếp tục.
6. Nhấn **Nộp bài ngay** (hoặc nộp khi hết 50 phút). Bài được chấm tự động, lưu lịch sử theo hồ sơ; kết quả có **toàn bộ câu hỏi, các phương án A/B/C/D, đáp án và lời giải chi tiết**; phần Đúng/Sai giải thích từng nhận định.
7. Giáo viên có thể dùng **Xuất báo cáo JSON**, in/lưu PDF từ màn hình kết quả; dữ liệu tập trung cần bật máy chủ tùy chọn riêng.

## Thang điểm áp dụng tại WebApp

- 18 câu phần I × 0,25 = 4,50 điểm.
- 16 nhận định Đúng/Sai phần II × 0,25 = 4,00 điểm.
- 6 câu trả lời ngắn phần III × 0,25 = 1,50 điểm.
- Tổng 10 điểm cho đề 2 và đề 3. Với đề 1, câu III.6 chưa đủ căn cứ do nguồn mâu thuẫn và **không tính điểm tự động**. WebApp hiển thị điểm thô trên 9,75 và quy đổi về 10 để công bằng.
- Câu chưa trả lời tính 0. Câu Đúng/Sai chấm riêng từng nhận định, không phải đúng cả bốn mới có điểm.
- Câu nhập số dùng dung sai nhỏ tuyệt đối để chấp nhận số thập phân do làm tròn; giáo viên kiểm tra lại khi dùng kết quả cho đánh giá chính thức.

## Kiểm tra và hiệu đính

Đã đọc ba file Word nguồn (18 MCQ + 4 Đúng/Sai + 6 trả lời ngắn mỗi file), khôi phục công thức nằm trong đối tượng phương trình qua bản trực quan và kiểm tra cấu trúc 84 câu. Một số lỗi đáng chú ý được ghi rõ tại **Danh_sach_hieu_dinh_va_cau_can_ra_soat.md**; không âm thầm cho điểm theo một đáp án nguồn sai. Dùng học sinh ôn tập trước; giáo viên nên duyệt lại cả ba đề trước khi sử dụng làm điểm kiểm tra chính thức.

## Dữ liệu và bảo mật

Lịch sử và bản nháp lưu **cục bộ** theo trình duyệt. Không có đồng bộ tập trung chỉ với file HTML. Nếu cần thống kê tổng học sinh từ nhiều máy, giáo viên phải triển khai `server_local.py` theo hướng dẫn của phiên bản trước, có kết nối nội bộ và sự đồng ý gửi dữ liệu học sinh. Khi đổi trình duyệt/đổi máy, sử dụng chức năng xuất/nhập dữ liệu; không tự nhận có lưu đám mây hay bảo mật phân quyền giáo viên-học sinh trong một file ngoại tuyến.

## Đã kiểm thử

- Cú pháp JavaScript; cấu trúc 3 đề 84 câu.
- Luồng học sinh nhập hồ sơ, chọn đề, chọn A-D, Đúng/Sai, nhập số, lưu tạm và nộp bài.
- Điểm tối đa cho mỗi đề đúng toàn bộ (10/10 theo thang hợp lệ), 0/10 khi bỏ trống, hiển thị 28 lời giải sau nộp.
- Không mất menu 5 trò chơi của bản gốc; hiển thị trên điện thoại 390 px không tràn ngang.

**Hạn chế kiểm thử:** Môi trường trình duyệt tự động chặn điều hướng trực tiếp tới URL `file://`, nên kiểm thử giao diện được tiến hành bằng cách nạp HTML vào Chromium và mô phỏng bộ lưu trữ cục bộ. Người dùng nên xác nhận lưu dữ liệu sau khi nhấp đúp mở file trên máy thực tế.
