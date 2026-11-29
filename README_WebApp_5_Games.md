# WEBAPP HÓA HỌC 10 – TỔNG HỢP 5 TRÒ CHƠI TƯƠNG TÁC

## Mở ứng dụng
1. Tải `index.html` vào máy tính.
2. Mở bằng trình duyệt Chrome hoặc Microsoft Edge. Đây là tệp HTML tự chứa, không cần kết nối Internet hoặc cài đặt thư viện ngoài.
3. Chọn mục **Bộ 5 trò chơi** ở thanh điều hướng, sau đó chọn một trong năm trò chơi.
4. Có thể sử dụng thêm **Lộ trình học**, **Luyện tập**, **Thi thử**, **Thẻ ghi nhớ**, **Tiến độ** và **Tập trung**.

## Danh sách 5 trò chơi
1. **Sứ mệnh Electron** – 5 trạm thu thập lõi năng lượng.
2. **Thám tử Oxi hóa – Khử** – 5 hồ sơ tìm manh mối khoa học.
3. **Nhà máy Luyện kim** – 5 công đoạn xử lý phản ứng luyện kim.
4. **Đường đua Electron** – 5 chặng tăng dần độ khó.
5. **Giải mã Phòng thí nghiệm** – 5 ổ khóa hóa học.

## Luật chơi
- Mỗi trò chơi gồm 5 câu trắc nghiệm, mỗi câu có bốn đáp án A, B, C, D.
- Đúng ngay lần đầu: 10 điểm. Xem gợi ý rồi trả lời đúng: 7 điểm. Trả lời sai, sau đó thử lại và đúng: 5 điểm.
- Mỗi câu chỉ được ghi điểm một lần; học sinh phải hoàn thành câu hiện tại mới sang thử thách tiếp theo.
- Có màn hình phản hồi tích cực và lời giải sau khi trả lời đúng, cùng phần tổng kết chi tiết.
- Có thể chơi lại và đổi trò chơi.

## Hai chế độ
**Học sinh:** Luyện tập, chơi 5 trò chơi, học bài, thi thử, xem lời giải, sử dụng flashcards, theo dõi mục tiêu và tiến độ.

**Giáo viên:** Bật **Giáo viên** tại thanh bên → chọn **Quản lý nội dung** để xem ngân hàng, thêm/sửa/xóa câu, xác nhận đáp án trước khi bật chấm tự động, chỉnh bài học, nhập/xuất JSON và xem báo cáo do học sinh tự xuất/gửi.

**Cảnh báo bảo mật:** Hai chế độ dùng chung một file HTML; việc chuyển vai trò không yêu cầu mật khẩu. Ngân hàng đáp án nằm trong mã ứng dụng và không được coi là bí mật. Muốn quản lý nhiều tài khoản có phân quyền thực sự cần một hệ thống máy chủ.

## Nội dung và nguồn
- Ngân hàng có **173 câu khác mã**: 153 câu từ ngân hàng chung đã được tuyển chọn trong bản WebApp trước và 20 câu riêng của Game số 2–5. Game số 1 sử dụng 5 câu được chọn từ ngân hàng chung, nên không sao chép thêm.
- Bộ học liệu có **6 phần học**, **35 thẻ ghi nhớ**, có sơ đồ tư duy chương 4 được nhúng ngay trong HTML.
- Ngân hàng được phân loại theo 4 mức: Nhận biết, Thông hiểu, Vận dụng tính toán, Vận dụng cao tính toán.
- 20 câu trò chơi mới đã kiểm tra về số oxi hóa, cân bằng phương trình và phép tính. 153 câu kế thừa mới được kiểm tra cấu trúc/định dạng ở lượt hợp nhất; giáo viên nên rà soát chuyên môn riêng trước khi dùng làm bài kiểm tra chính thức.
- Không tự chấm câu tự luận nguồn chưa có đáp án xác định hoặc còn thiếu công thức.

## Lưu tiến độ và sao lưu
- WebApp sử dụng lưu trữ cục bộ của trình duyệt khi được cấp quyền (localStorage).
- Tại **Quản lý nội dung → Sao lưu & nhập liệu**, nên tải bản sao JSON khi thay máy hoặc trước khi xóa dữ liệu trình duyệt.
- Học sinh có thể xuất báo cáo kết quả và gửi tệp cho giáo viên để nhập, không tự động đồng bộ qua Internet.
- Khi mở HTML ngoại tuyến từ ổ đĩa, chính sách lưu dữ liệu có thể khác nhau giữa trình duyệt; nên thử trước trên máy thực tế.

## Kiểm thử
- Đã kiểm tra 5 game trên Chromium qua cách nạp HTML trực tiếp: chọn game, chạy 5 câu, trả lời sai, thử lại, xem gợi ý, điểm 10/7/5, hoàn thành game, lưu kết quả trong phiên.
- Đã kiểm tra bài học, luyện tập, thi thử, thêm câu hỏi của giáo viên và bố cục điện thoại 390 px.
- Kiểm thử cú pháp JavaScript và cấu trúc 173 câu đạt yêu cầu. Không ghi nhận lỗi JavaScript trong các luồng đã thực hiện.
- Môi trường thử nghiệm chặn điều hướng trực tiếp `file://`; do đó thao tác nhấp đúp mở tệp và lưu tiến độ qua nhiều lần mở thực tế chưa được kiểm chứng tại đây.

## Cấu trúc gói bàn giao
- `index.html`: WebApp chạy ngoại tuyến (tự chứa toàn bộ hình ảnh, mã và dữ liệu).
- `Ngan_hang_173_cau_Hoa10.json`: ngân hàng câu hỏi để lưu trữ và chỉnh sửa.
- `Huong_dan_Giao_vien_5_games.md`: danh sách 25 câu dùng trong 5 game, đáp án và lời giải.
- `So_do_tu_duy_Chuong_4.png`: ảnh sơ đồ tư duy gốc.
- `Tai_lieu_goc/`: 10 tài liệu Word do giáo viên cung cấp.
