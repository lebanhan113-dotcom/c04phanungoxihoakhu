# HƯỚNG DẪN WEBAPP HÓA HỌC 10 – 5 TRÒ CHƠI (BẢN NÂNG CẤP)

**Chuyên đề 4: Phản ứng oxi hóa – khử**  
**Tác giả giải pháp:** Giáo viên: Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang).

## 1. Các tệp bàn giao

- `index.html`: **ứng dụng chính**, chạy độc lập không cần Internet; có 2 giao diện giáo viên/học sinh.
- `Ngan_hang_173_cau_Hoa10.json`: 173 câu trắc nghiệm 4 phương án của bản hợp nhất.
- `Ngan_hang_Dung_Sai_Hoa10.json`: **16 câu Đúng/Sai, mỗi câu 4 nhận định (64 nhận định)**, mỗi ý có đáp án và giải thích.
- `server_local.py`: **máy chủ nội bộ tùy chọn**, dùng SQLite để tập trung lượt truy cập và bài nộp từ nhiều thiết bị.
- `Sơ đồ tư duy chương 4.png`: sơ đồ đã dùng để thiết kế màu, nội dung và lộ trình.
- Mười tệp Word tài liệu nguồn của giáo viên.

## 2. Cách mở WebApp ngoại tuyến

1. Tải `index.html` về máy (hoặc giải nén gói ZIP).
2. Mở `index.html` bằng **Google Chrome** hoặc **Microsoft Edge**.
3. Chọn **Hồ sơ học sinh** → nhập **Họ và tên** và **Lớp** → **Lưu hồ sơ**.
4. Học sinh chọn một phần học, bài luyện, bài thi hoặc một trong 5 trò chơi.
5. Khi nộp bài, màn hình kết quả liệt kê **đầy đủ câu hỏi, các phương án hoặc nhận định, câu trả lời của học sinh, đáp án đúng và lời giải chi tiết**.
6. Bấm **Xuất kết quả JSON** để sao lưu hoặc gửi giáo viên; có thể **In / Lưu PDF** trong giao diện kết quả.

### Giữ dữ liệu trên cùng máy

Bài làm và hồ sơ được lưu trong `localStorage` của trình duyệt. Học sinh cần sử dụng **cùng trình duyệt, cùng thiết bị và cùng hồ sơ** để xem lại lịch sử. Không xóa dữ liệu trang web hoặc chuyển sang chế độ ẩn danh. Bộ nhớ trình duyệt có giới hạn, WebApp giữ tối đa 500 bài làm gần nhất; hãy xuất báo cáo thường xuyên. Nếu trình duyệt từ chối lưu ở chế độ mở tệp, sử dụng một trình duyệt thông dụng với quyền lưu trữ được cấp hoặc một máy chủ HTTP nội bộ.

Lưu ý: *đổi tên/lớp có thể làm lịch sử xuất hiện ở hồ sơ khác; để phân biệt hai học sinh trùng họ tên cùng lớp trong mô hình này cần bổ sung mã học sinh xác thực trong phiên bản máy chủ chính thức.*

## 3. Hướng dẫn từng nội dung

| Mục | Học sinh thực hiện | Kết quả |
|---|---|---|
| Tổng quan | Nhập hồ sơ, chọn hoạt động | Xem tiến độ, số game đã chơi, vào mục mong muốn |
| Lộ trình học | Chọn 1 trong 6 phần, đọc kiến thức, ví dụ, sơ đồ tư duy; đánh dấu hoàn thành | Lưu tiến độ bài học |
| Luyện tập A–D | Chọn chủ đề, mức độ, số câu rồi trả lời | Phản hồi, tính điểm, xem toàn bộ câu và lời giải |
| Đúng / Sai | Chọn số câu/mức độ, đánh giá 4 nhận định/câu và nộp bài | Chấm từng ý 2,5 điểm; hiện đáp án và lời giải của từng nhận định |
| Bộ 5 trò chơi | Chọn một trong 5 game và hoàn thành 5 trạm | 10/7/5 điểm tùy lượt trả lời/gợi ý; huy hiệu và giải thích |
| Thi thử | Chọn số câu và thời gian, nộp bài hoặc hết giờ tự chấm | Lưu điểm; hiện toàn bộ câu, phương án, đáp án, lời giải |
| Flashcards | Lật thẻ, đánh dấu nhớ/chưa nhớ | Luyện ghi nhớ |
| Tiến độ | Xem lịch sử theo hồ sơ, bấm Chi tiết | Báo cáo từng lượt làm, xuất JSON |
| Tập trung | Đặt thời gian, bắt đầu / tạm dừng | Quản lý thời gian học |
| Hướng dẫn | Bấm từng mục hướng dẫn trong ứng dụng | Mở đúng chức năng |

Trong mỗi mục có nút **Xem hướng dẫn**. Giáo viên có thể hướng dẫn học sinh mở mục **Hướng dẫn sử dụng** trước khi luyện tập lần đầu.

## 4. Năm trò chơi

1. **Sứ mệnh Electron** – thu thập các lõi năng lượng.
2. **Thám tử Oxi hóa – Khử** – điều tra dấu vết nhường/nhận electron.
3. **Nhà máy Luyện kim** – vượt thử thách phản ứng hoàn nguyên quặng.
4. **Đường đua Electron** – đua qua năm chặng tăng dần độ khó.
5. **Giải mã Phòng thí nghiệm** – mở năm khóa kiến thức.

Các game dùng chung kết quả và ngân hàng câu hỏi, nhưng mỗi game có bối cảnh, hình ảnh và thử thách riêng.

## 5. Chế độ giáo viên

Mở **Quản lý nội dung** → chuyển sang vai trò **Giáo viên**. Có các tab:

- **Ngân hàng câu hỏi**: lọc, tra cứu, sửa, xóa câu A–D.
- **Thêm / sửa câu**: nhập bốn lựa chọn, đáp án đúng, lời giải, chủ đề, mức độ; bật chấm sau khi đã kiểm tra đáp án.
- **Câu đúng / sai**: sửa 16 câu mẫu hoặc thêm câu mới; từng câu cần **4 nhận định** có nội dung, Đúng/Sai, giải thích. Có thể nhập/xuất JSON.
- **Bài học**: biên tập nội dung các phần học.
- **Báo cáo**: xem thống kê cục bộ, nhập các báo cáo JSON do học sinh gửi, xuất CSV; kết nối máy chủ thống kê nếu có.
- **Sao lưu & nhập liệu**: xuất/nhập ngân hàng và khôi phục dữ liệu từ tệp sao lưu.

**Hai vai trò trên `index.html` không phải cơ chế đăng nhập bảo mật**. Đáp án có trong HTML nên không dùng như hệ thống thi chính thức bảo mật.

## 6. Hai cách lưu kết quả – giải thích bắt buộc

### A. Không có máy chủ (mặc định, hoàn toàn ngoại tuyến)

- Bài làm, họ tên và lớp được lưu trên **trình duyệt đang dùng**.
- Giáo viên xem được lượt mở tệp và các học sinh đã làm bài **trong dữ liệu hiện có trên máy giáo viên**, cộng với các báo cáo JSON đã nhập.
- Muốn tổng hợp học sinh từ nhiều thiết bị, yêu cầu các em **Xuất kết quả JSON** rồi nhập các báo cáo vào máy giáo viên.
- **Không thể đếm chính xác lượt truy cập / học sinh trên toàn trường từ các bản `index.html` rời rạc.**

### B. Có máy chủ SQLite (tùy chọn, dành cho nhiều thiết bị cùng mạng LAN)

Giáo viên cần có **Python 3.9+** trên máy làm nơi lưu kết quả. Tạo mã quản trị đủ dài và giữ bí mật.

Trên Windows **PowerShell**, trong thư mục chứa `server_local.py`, thực hiện:

```powershell
$env:CHEM_ADMIN_TOKEN = "HAY-DAT-MOT-CHUOI-NGAU-NHIEN-DAI-RIENG"
python server_local.py --host 0.0.0.0 --port 8765
```

Trên Linux/macOS:

```bash
export CHEM_ADMIN_TOKEN='HAY-DAT-MOT-CHUOI-NGAU-NHIEN-DAI-RIENG'
python3 server_local.py --host 0.0.0.0 --port 8765
```

1. Xác định **IP LAN** của máy giáo viên, ví dụ `192.168.1.10` (đây chỉ là ví dụ, dùng IP thực tế của máy).
2. Máy giáo viên cần mở cổng TCP **8765** trên mạng nội bộ được tin cậy. Không mở cổng này ra Internet.
3. Kiểm tra trên máy học sinh bằng đường dẫn `http://IP-MAY-GIAO-VIEN:8765/health`.
4. Mỗi học sinh mở `index.html` trên máy mình, vào **Hồ sơ học sinh**, nhập họ tên/lớp, địa chỉ `http://IP-MAY-GIAO-VIEN:8765`, đánh dấu ô **đồng ý gửi dữ liệu** rồi lưu.
5. Học sinh nộp bài: kết quả lưu trên trình duyệt và, khi kết nối thành công, gửi lên máy chủ. Nếu mất kết nối, bài chưa gửi được xếp hàng và WebApp sẽ thử gửi lại khi có cơ hội.
6. Máy giáo viên chọn **Quản lý nội dung → Báo cáo**, nhập **địa chỉ máy chủ**, nhập **mã quản trị**, bấm **Tải thống kê tập trung**.
7. Có thể bấm **Xuất toàn bộ bài nộp máy chủ** để tải JSON tổng hợp có các câu, đáp án của học sinh và kết quả.

Dữ liệu SQLite nằm ở tệp `hoa10_ketqua.sqlite3` (và có thể có tệp `-wal`, `-shm` trong khi máy chủ hoạt động). Dừng máy chủ trước khi sao lưu SQLite.

**Thống kê server:** tổng lượt truy cập đã ghi nhận, số trình duyệt khác nhau (không phải số người tuyệt đối), số học sinh có bài, số học sinh tham gia thi thử/Đúng–Sai, số lượt bài thi, kết quả gần nhất. Hai học sinh trùng họ tên cùng lớp có thể bị đếm thành một; số liệu không tính những người chưa kết nối/đồng ý chia sẻ.

### Lưu ý an toàn và bảo vệ dữ liệu

- Chỉ tổ chức trên mạng trường/lớp được kiểm soát; tránh Internet công cộng. HTTP LAN **không mã hóa** nội dung trên đường truyền.
- Máy chủ mẫu chỉ bảo vệ **trang báo cáo** bằng mã quản trị. Đầu nhận bài không có xác thực học sinh, vì thế chưa chống được việc gửi bài giả mạo. **Không dùng để tổ chức thi chính thức hoặc triển khai Internet trực tiếp.**
- Khi triển khai chính thức, cần có HTTPS, tài khoản, kiểm soát quyền truy cập, sao lưu, thời hạn lưu và quy trình xóa dữ liệu theo quy định của đơn vị.
- Không đưa mã quản trị vào tệp HTML phân phối cho học sinh.
- Học sinh có thể xóa **lịch sử riêng cục bộ** trong trang Hồ sơ. Thao tác này **không** xóa bản sao trên máy chủ; cần giáo viên quản lý và xóa tại máy chủ nếu được yêu cầu.

## 7. Kiểm tra nội dung và giới hạn

- Ngân hàng sẵn có: **173 câu trắc nghiệm A–D**, xây dựng từ bản hợp nhất trước; kiểm tra đủ trường và đáp án hợp lệ về cấu trúc, **chưa thẩm định độc lập bằng tay toàn bộ đáp án từ 153 câu cũ**.
- Bổ sung: **16 câu Đúng/Sai (64 nhận định)** được biên soạn có giải thích, phân theo 4 mức độ. Không đồng nhất số lượng này với toàn bộ bài Đúng/Sai có trong tài liệu Word.
- WebApp không tích hợp mô hình AI hội thoại, không có hệ thống tài khoản và máy chủ mặc định.
- Kiểm thử Chromium đã chạy qua hồ sơ học sinh, Đúng/Sai, luyện tập A–D, thi thử, game, hồ sơ đổi người, báo cáo giáo viên và giao diện di động. Máy chủ SQLite đã được kiểm tra bằng các yêu cầu HTTP trong môi trường dựng. Vì môi trường trình duyệt kiểm thử hạn chế điều hướng trực tiếp `file://`, **cần xác nhận thực tế thao tác nhấp đúp và lưu dữ liệu qua nhiều lần mở trên máy sử dụng**.

**Tác giả giải pháp: Giáo viên: Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang).**
