# ZAME Studio • Animation Starter Kit 1.1

![Quy trình từ brief đến video](docs/workflow.svg)

**[Hướng dẫn tiếng Việt có hình](docs/guide.md)** · [15 phong cách](docs/styles.md) · [Storyboard mẫu](examples/demo/storyboard.md)

Tải từ GitHub bằng **Code → Download ZIP** rồi giải nén hoặc dùng Git

    git clone https://github.com/zmstudio779-source/Zame-Studio-.git zame-studio
    cd zame-studio


Bộ công cụ dòng lệnh và hướng dẫn sản xuất 15 phong cách hoạt hình. Mở docs/styles.md để chọn hướng. Năm thư mục skills/zame-* chứa hướng dẫn SKILL.md cho trợ lý AI, có thể đọc trực tiếp. Không có model tạo video tích hợp.

## Dùng nhanh
Cài Python 3.10 trở lên. Mở terminal tại thư mục chứa zame.py. Trên Windows có thể thay python bằng py.

    python zame.py examples/daily.json

Mở out/storyboard.md, out/captions.srt và các prompt 01.txt đến 06.txt. Xem kết quả mẫu trong examples/demo. Sao chép JSON để sửa nội dung, thời lượng từng cảnh và aspect (16:9, 9:16 hoặc 1:1). Chương trình ghi lại prompt và phụ đề khi chạy lại. Dùng --out để tách dự án.

## Ghép video
Cài FFmpeg có libx264 và ffprobe trong PATH. Tạo media và đặt 01.mp4, 02.mp4... theo thứ tự cảnh. Mỗi clip phải dài ít nhất bằng thời lượng cảnh. Chạy

    python zame.py examples/daily.json --media media --out out/final

Kết quả film.mp4 30fps, H.264/AAC. Clip dài được cắt từ đầu, clip không tiếng được thêm khoảng lặng. Tỷ lệ khác khung sẽ có viền. File MP4 có sẵn không bị ghi đè. Phụ đề rời theo thời gian cảnh, cần căn theo thoại thật. Không tự tạo giọng, nhạc hay ghép màn hình app.

## Nguồn và mở rộng
vendor/contentskills chứa 9 bộ hướng dẫn chọn lọc từ https://github.com/blotato/contentskills kèm LICENSE và thông báo bên thứ ba. Các lệnh phụ thuộc pipeline gốc cần bản upstream đầy đủ. Không tự động cài đặt hoặc đăng nội dung.

- https://github.com/doorlessai/stickman-video-director — workflow người que
- https://github.com/remotion-dev/remotion — dựng bằng React
- https://github.com/ManimCommunity/manim — minh họa kiến thức
- https://github.com/motion-canvas/motion-canvas — animation TypeScript
- https://github.com/mrdoob/three.js — 3D
- https://github.com/greensock/GSAP — motion graphics
- https://github.com/Comfy-Org/ComfyUI — workflow hình ảnh
- https://github.com/blender/blender — dựng hình và rig
- https://github.com/FFmpeg/FFmpeg — hậu kỳ

## Kiểm thử và giấy phép

Chạy `python smoke.py` để dựng video thử bằng 6 clip màu tự sinh, không cần tài khoản AI. Tệp thử tự xóa sau khi kiểm tra. Chỉ dùng dữ liệu giả khi đóng góp ví dụ. Kiểm tra git status trước khi commit.

Mã dự án theo [MIT](LICENSE). Tài liệu và mã bên thứ ba giữ [giấy phép gốc](vendor/contentskills/LICENSE).
