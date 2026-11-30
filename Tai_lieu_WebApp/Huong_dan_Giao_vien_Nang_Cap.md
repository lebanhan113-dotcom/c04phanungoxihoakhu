# HƯỚNG DẪN DÀNH CHO GIÁO VIÊN – BẢN NÂNG CẤP CHUYÊN ĐỀ 4

**Tác giả giải pháp:** Giáo viên: Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang).

## Đối tượng và mục tiêu

Hóa học 10; hệ thống hóa số oxi hóa, chất oxi hóa và chất khử, phương pháp thăng bằng electron, bảo toàn electron và vận dụng vào luyện kim. Kết hợp năm trò chơi, trắc nghiệm bốn phương án, đúng/sai bốn nhận định, bài luyện và thi thử. Câu hỏi phân tầng Nhận biết – Thông hiểu – Vận dụng tính toán – Vận dụng cao tính toán.

## Gợi ý tổ chức giờ học

- **Khởi động (3–5 phút):** chọn một trong năm game và ba trạm đầu tiên (hoặc chạy hết nếu thời lượng cho phép).
- **Hình thành kiến thức (15–20 phút):** dùng Lộ trình học và sơ đồ tư duy.
- **Luyện tập (10–12 phút):** 5–10 câu A–D, sau đó 2–3 câu đúng/sai gồm bốn nhận định mỗi câu.
- **Củng cố và phản hồi (5–7 phút):** cho học sinh nộp, đọc lời giải từng câu và trình bày lỗi sai hay gặp.

## Quản lý học sinh và lớp

1. Trước giờ học, yêu cầu học sinh nhập đúng **họ tên và lớp**.
2. Với phòng máy dùng chung, nhắc học sinh đổi hồ sơ trước khi làm bài. Lịch sử chỉ được xem theo cặp họ tên–lớp, lưu riêng trên trình duyệt.
3. Nếu không dùng máy chủ, thu báo cáo JSON của học sinh, nhập vào tab **Báo cáo** của giáo viên.
4. Nếu dùng máy chủ, cấu hình server theo README, lấy báo cáo đã ghi nhận bằng mã quản trị.
5. Đối chiếu kết quả học sinh với câu hỏi và lời giải, không sử dụng điểm tự động làm căn cứ duy nhất cho đánh giá chính thức.

## Bài tập Đúng / Sai

Mỗi câu có 4 ý a–d. Mỗi nhận định đúng 2,5 điểm; tối đa 10 điểm/câu. Có đủ bốn mức độ nhận thức; giáo viên có thể chỉnh đáp án trong **Quản lý nội dung → Câu đúng / sai**, nhập hoặc xuất JSON. Khi biên soạn câu mới, bắt buộc kiểm tra tính đúng đắn từng nhận định và lời giải.

## Chấm và xem lời giải

Sau khi học sinh nhấn nộp, hệ thống hiển thị toàn bộ nội dung câu, 4 đáp án A–D hoặc 4 nhận định đúng/sai, lựa chọn của học sinh, đáp án chính xác và giải thích. Có thể in hoặc xuất kết quả JSON.

## Thống kê cần diễn giải chính xác

- **Lượt mở ứng dụng cục bộ:** số lần mở đã ghi nhận trên trình duyệt hiện tại.
- **Học sinh tham gia cục bộ:** số cặp họ tên+lớp có lịch sử bài làm trong dữ liệu máy hiện tại và các báo cáo nhập tay.
- **Học sinh tham gia bài thi:** số cặp họ tên+lớp có bài thi thử hoặc Đúng/Sai trong dữ liệu đã thu.
- **Thống kê trung tâm:** chỉ khi chạy `server_local.py` và thiết bị học sinh cấu hình, đồng ý gửi dữ liệu.

Không gọi số trình duyệt truy cập là số học sinh duy nhất của toàn trường. Nếu học sinh dùng chung máy hoặc trùng họ tên, cần xác minh trực tiếp danh sách lớp.

## Thẩm định ngân hàng

Bản nâng cấp giữ nguyên 173 câu hỏi A–D từ bản hợp nhất; mới có thêm 16 câu Đúng/Sai (64 nhận định) được biên soạn và kiểm tra về kiến thức. Trước khi sử dụng đề thi thử để lấy điểm chính thức, giáo viên nên kiểm định lại các đáp án ngân hàng kế thừa, đặc biệt câu có dữ kiện được chuyển từ đối tượng hình ảnh/công thức nhúng trong Word.
