# Hệ Thống Quản Lý và Hiển Thị Sản Phẩm Cà Phê (Aroma Blend)

Dự án này là website quản lý và giới thiệu sản phẩm của một chuỗi cửa hàng cà phê (Coffee Shop), được xây dựng theo mô hình **MVC** kết hợp giữa Frontend đẹp mắt và RESTful API backend.

---

## 🛠️ Công Nghệ Sử Dụng

### Frontend
- **HTML5 & CSS3**: Cấu trúc và giao diện hiện đại phong cách Coffee Shop (Tông màu nâu, vàng đồng, beige).
- **Bootstrap 5 & Icons**: Hỗ trợ thiết kế responsive, các nút và biểu tượng đẹp mắt.
- **JavaScript ES6**: Xử lý logic động (AJAX), Fetch API, lọc danh mục và tìm kiếm tức thời không cần tải lại trang.

### Backend
- **Python Flask**: Framework xây dựng RESTful API.
- **Flask_SQLAlchemy**: ORM quản lý thực thể dữ liệu.
- **Flask_Cors**: Cho phép kết nối và xử lý yêu cầu Cross-Origin giữa Frontend và Backend.
- **pyodbc**: Thư viện kết nối SQL Server từ Python.

### Database
- **SQL Server**: Lưu trữ và quản trị dữ liệu.

---

## 📂 Cấu Trúc Dự Án

```txt
coffee-shop/
│
├── backend/
│   ├── app.py                # Điểm khởi chạy Flask API
│   ├── config.py             # Cấu hình kết nối SQL Server
│   ├── requirements.txt      # Khai báo các thư viện Python cần dùng
│   ├── test_db.py            # Script kiểm tra nhanh kết nối database
│   │
│   ├── models/
│   │   ├── __init__.py       # Khởi tạo db SQLAlchemy
│   │   ├── product.py        # Model cho bảng Products
│   │   └── category.py       # Model cho bảng Categories
│   │
│   ├── routes/
│   │   ├── product_routes.py # API CRUD cho sản phẩm
│   │   └── category_routes.py# API lấy danh sách danh mục
│   │
│   └── database/
│       └── init.sql          # Script tạo bảng và dữ liệu mẫu
│
├── frontend/
│   ├── index.html            # Trang khách hàng (Showcase sản phẩm)
│   ├── admin.html            # Trang quản trị (Dashboard CRUD)
│   │
│   ├── css/
│   │   ├── style.css         # Style cho trang chủ khách hàng
│   │   └── admin.css         # Style cho trang dashboard quản trị
│   │
│   └── js/
│       ├── main.js           # Xử lý logic hiển thị & bộ lọc khách hàng
│       └── admin.js          # Xử lý AJAX CRUD, kiểm tra nhập liệu trang admin
│
└── README.md                 # Hướng dẫn chi tiết setup & vận hành
```

---

## ⚙️ Hướng Dẫn Cài Đặt & Chạy Hệ Thống

### Bước 1: Khởi Tạo Cơ Sở Dữ Liệu SQL Server
1. Mở **SQL Server Management Studio (SSMS)** hoặc Azure Data Studio.
2. Kết nối tới SQL Server cục bộ (localhost).
3. Chạy lệnh SQL để tạo cơ sở dữ liệu:
   ```sql
   CREATE DATABASE CoffeeShopDB;
   ```
4. Chọn cơ sở dữ liệu vừa tạo và thực thi toàn bộ mã script trong tệp [init.sql](file:///d:/CNPM/coffee-shop/backend/database/init.sql) để tạo các bảng `Categories`, `Products` và chèn hơn 10 sản phẩm cà phê mẫu.

---

### Bước 2: Thiết Lập Backend (Python Flask)
1. Mở terminal tại thư mục `backend/` và kích hoạt Virtual Environment (nếu có):
   ```powershell
   # Trên Windows PowerShell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
2. Cài đặt các thư viện cần thiết:
   ```bash
   pip install -r requirements.txt
   ```
3. Kiểm tra kết nối tới SQL Server bằng script test:
   ```bash
   python test_db.py
   ```
   *Nếu hiển thị thông báo `[SUCCESS] Connected Successfully!`, cấu hình đã hoàn toàn chính xác.*
4. Khởi chạy Flask server:
   ```bash
   python app.py
   ```
   *Server sẽ chạy tại địa chỉ: `http://127.0.0.1:5000`*

---

### Bước 3: Khởi Chạy Frontend
Vì ứng dụng kết nối qua API sử dụng **Fetch API** và **CORS** đã được cấu hình đầy đủ ở Backend, bạn có thể chạy Frontend bằng hai cách:
1. **Cách đơn giản**: Nhấp đúp chuột trực tiếp vào tệp `frontend/index.html` và `frontend/admin.html` để mở bằng trình duyệt web.
2. **Cách chuyên nghiệp (Dev Server)**: Sử dụng các tiện ích Live Server trong VS Code, hoặc chạy một HTTP Server đơn giản từ python ngay tại thư mục `frontend/`:
   ```bash
   python -m http.server 8000
   ```
   Sau đó truy cập: `http://127.0.0.1:8000/index.html`

---

## 🧪 Kiểm Tra API (Testing)

Bạn có thể kiểm tra trực tiếp các API bằng công cụ như Postman, hoặc dùng công cụ dòng lệnh `curl` như yêu cầu:

### 1. Lấy danh sách sản phẩm (GET)
```bash
curl http://127.0.0.1:5000/api/products
```

### 2. Thêm mới sản phẩm (POST)
```bash
curl -X POST http://127.0.0.1:5000/api/products -H "Content-Type: application/json" -d "{\"name\":\"Espresso Macchiato\",\"price\":49000,\"category_id\":1,\"status\":\"C\u00f2n h\u00e0ng\",\"description\":\"Espresso v\u1edbi m\u1ed9t th\u00eca b\u1ecdt s\u1eefa n\u00f3ng tr\u00ean b\u1ec1 m\u1eb7t.\",\"image_url\":\"\"}"
```

### 3. Cập nhật sản phẩm (PUT)
```bash
curl -X PUT http://127.0.0.1:5000/api/products/1 -H "Content-Type: application/json" -d "{\"name\":\"Espresso Sieu Dam Da\",\"price\":38000,\"category_id\":1,\"status\":\"C\u00f2n h\u00e0ng\",\"description\":\"Espresso sieu dam da vi caphe.\",\"image_url\":\"\"}"
```

### 4. Xóa sản phẩm (DELETE)
```bash
curl -X DELETE http://127.0.0.1:5000/api/products/11
```

---

## 🛠️ Hướng Dẫn Sửa Lỗi Phổ Biến (Troubleshooting)

### 1. Lỗi kết nối `pyodbc.Error: ... [Microsoft][ODBC Driver Manager]`
- **Nguyên nhân**: Hệ thống của bạn chưa cài đặt phiên bản ODBC Driver khớp với cấu hình trong `config.py` (ODBC Driver 17 for SQL Server).
- **Cách khắc phục**:
  - Tải và cài đặt **Microsoft ODBC Driver 17 for SQL Server** trực tiếp từ trang chủ Microsoft.
  - Hoặc nếu máy bạn có sẵn ODBC Driver 18, cập nhật dòng kết nối trong [config.py](file:///d:/CNPM/coffee-shop/backend/config.py):
    ```python
    SQLALCHEMY_DATABASE_URI = "mssql+pyodbc://@localhost/CoffeeShopDB?driver=ODBC+Driver+18+for+SQL+Server&trusted_connection=yes&trustServerCertificate=yes"
    ```
    *(Cần thêm `trustServerCertificate=yes` đối với Driver 18+ để bỏ qua chứng chỉ SSL cục bộ).*

### 2. Lỗi Instance SQL Server (ví dụ: SQLEXPRESS)
- **Nguyên nhân**: SQL Server đang cài dưới dạng một Instance cụ thể tên là `SQLEXPRESS` chứ không phải cổng mặc định `localhost`.
- **Cách khắc phục**: Đổi `localhost` thành `localhost\\SQLEXPRESS` hoặc `.\\SQLEXPRESS` trong tệp [config.py](file:///d:/CNPM/coffee-shop/backend/config.py) và [test_db.py](file:///d:/CNPM/coffee-shop/backend/test_db.py).

### 3. Lỗi CORS block ở trình duyệt khi mở trực tiếp file HTML
- **Nguyên nhân**: Một số trình duyệt chặn yêu cầu từ file hệ thống cục bộ (`file://`) gửi tới API cục bộ (`http://localhost`).
- **Cách khắc phục**: Chạy Frontend qua một HTTP server đơn giản hoặc Live Server như hướng dẫn ở bước 3 phần cài đặt. Ở Backend chúng tôi đã bật sẵn `CORS(app)` nên lỗi này thường đã được giải quyết triệt để.
