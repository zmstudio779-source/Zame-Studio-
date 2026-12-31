# Từ ý tưởng đến MP4 trong 4 bước

![Sơ đồ sản xuất](workflow.svg)

## 1. Mở đúng thư mục

Trên Windows, giải nén ZIP rồi mở thư mục có `zame.py`. Nhập `powershell` vào thanh địa chỉ của File Explorer và nhấn Enter. Trên macOS hoặc Linux, mở Terminal tại thư mục này và thay `py` bằng `python3` trong các lệnh sau.

    py --version
    ffmpeg -version
    ffprobe -version

Dùng [Python 3.10+](https://www.python.org/downloads/). [FFmpeg](https://ffmpeg.org/download.html) có libx264 và ffprobe chỉ cần cho bước ghép video và kiểm thử. Nếu máy báo không tìm thấy lệnh, thêm thư mục bin vào PATH rồi mở lại terminal.

## 2. Chọn phong cách và viết brief

Chọn một nhóm ở [bảng phong cách](styles.md). Mở file SKILL.md tương ứng trong skills, đưa nội dung cho trợ lý AI cùng yêu cầu. Ví dụ

> Tạo brief giống cấu trúc examples/daily.json cho video dọc 30 giây về robot học làm bánh. Chia 6 cảnh, thoại tiếng Anh, giữ tạp dề vàng. Chỉ trả JSON.

Sao chép [daily.json](../examples/daily.json) thành my.json trong thư mục gốc. Sửa title, aspect, style và danh sách shots. Dùng 16:9, 9:16 hoặc 1:1. Mỗi cảnh cần số giây nguyên dương, hành động action, góc máy camera và line. Dùng chuỗi rỗng nếu không thoại. Ví dụ một cảnh

    {"seconds":4,"action":"A robot drops a bun.","camera":"Table close-up.","line":"Oops!"}

## 3. Duyệt kịch bản trước khi tạo clip

    py zame.py examples/daily.json --out out/preview

Đổi examples/daily.json thành my.json khi chạy dự án riêng. Đọc storyboard.md để kiểm tra tổng thời lượng. Mỗi tệp 01.txt, 02.txt… là một prompt riêng. Nếu dùng công cụ AI video, gắn cùng ảnh tham chiếu nhân vật cho các cảnh rồi thử một cảnh trước. CLI không gọi API hoặc tiêu credit.

![Timeline sáu đoạn](timeline.svg)

## 4. Ghép phim

Tạo thư mục media cạnh zame.py. Lưu clip theo đúng số và độ dài. Đoạn 03.mp4 cần ít nhất 6 giây trong ví dụ này. Có thể dùng video tự quay.

    py zame.py examples/daily.json --media media --out out/final

![Bố trí tệp](files.svg)

Mở out/final/film.mp4 và nạp captions.srt vào trình phát. Phụ đề tính theo toàn cảnh, không tự nhận diện giọng nói. Clip không tiếng sẽ có khoảng lặng. Muốn lồng tiếng, chèn nhạc, ghép giao diện hay kiểm tra logo, hãy xử lý riêng trong trình biên tập. Không dùng nội dung ví thật trong ví dụ công khai.

## Khi gặp lỗi

| Thông báo | Cách xử lý |
|---|---|
| Missing 03.mp4 | Kiểm tra đúng tên hai chữ số và đường dẫn media |
| shorter than | Dùng đoạn dài hơn hoặc giảm seconds và tạo lại timeline |
| File already exists | Dùng một thư mục --out mới |
| JSONDecodeError | Xóa hàng rào Markdown, kiểm tra dấu phẩy và ngoặc kép |
| Không thấy video | Chạy lệnh có --media. Lệnh đầu chỉ tạo tài liệu |

Chạy `py smoke.py` để thử từ đầu đến cuối bằng dữ liệu giả. Tài liệu của ContentSkills trong vendor được chọn lọc để đọc tham khảo. Các thành phần phụ thuộc kho gốc không được cài tự động.
