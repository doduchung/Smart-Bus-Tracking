Smart Bus Tracking System 🚌
Hệ thống giám sát xe buýt thời gian thực sử dụng công nghệ IoT và nền tảng Web hiện đại. Dự án cho phép người dùng theo dõi vị trí phương tiện trên bản đồ với độ trễ thấp và chuyển động mượt mà.

🚀 Công nghệ sử dụng
Phần cứng: ESP32 (Node IoT)

Backend: Python (Flask Framework)

Frontend: Leaflet.js, HTML5, CSS3, JavaScript

Giao thức: HTTP (RESTful API), JSON

Công cụ vẽ sơ đồ: draw.io

💡 Các tính năng chính
[x] Giám sát thời gian thực: Cập nhật vị trí xe buýt trên bản đồ số.

[x] Thuật toán nội suy: Tăng độ mượt mà cho marker xe buýt, loại bỏ hiện tượng giật lag khi dữ liệu GPS bị trễ.

[x] Dashboard trực quan: Hiển thị thông tin tốc độ, vị trí và ETA của xe.

[x] Giao diện Responsive: Hiển thị tốt trên cả trình duyệt máy tính và thiết bị di động.

🏗 Kiến trúc hệ thống
[Chèn ảnh sơ đồ khối hệ thống của bạn vào đây]
Ảnh sơ đồ kiến trúc hệ thống mô tả luồng từ ESP32 -> Server -> Web Browser.

📂 Cấu trúc thư mục
Plaintext
/smart-bus-tracking
├── /esp32_code       # Mã nguồn cho thiết bị ESP32 (Arduino IDE)
├── /flask_server     # Mã nguồn Backend Python
├── /frontend         # Giao diện Web (HTML, CSS, JS, Leaflet)
├── /docs             # Tài liệu thiết kế và sơ đồ
└── README.md
🛠 Hướng dẫn cài đặt
Phần cứng:

Kết nối ESP32 với mạng WiFi.

Nạp code trong thư mục /esp32_code vào ESP32.

Backend:

Cài đặt thư viện: pip install flask

Chạy server: python app.py

Frontend:

Mở file index.html hoặc truy cập trực tiếp qua địa chỉ server Flask.


🤝 Liên hệ
Nếu bạn có câu hỏi hoặc cần hỗ trợ về dự án, vui lòng liên hệ qua:

Email: hungbslangson@gmail.com

GitHub: https://github.com/doduchung

Dự án được thực hiện nhằm mục đích nghiên cứu và áp dụng công nghệ IoT vào quản lý vận tải công cộng.
