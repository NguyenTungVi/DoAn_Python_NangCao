# 🚀 Hướng dẫn cài đặt và chạy dự án Clinic Management

Tài liệu này hướng dẫn cách chạy project sau khi clone từ GitHub sang một máy tính mới, bao gồm cài đặt môi trường, cấu hình database và kiểm tra dữ liệu.

---

## 📥 1. Clone project từ GitHub

Mở terminal và chạy:

```bash
git clone https://github.com/NguyenTungVi/DoAn_Python_NangCao
cd Blog-Project
```

---

## ⚙️ 2. Tạo và kích hoạt môi trường ảo

Tạo virtual environment:

```bash
python -m venv venv
```

Kích hoạt môi trường:

* Windows:

```bash
venv\Scripts\activate
```

* MacOS / Linux:

```bash
source venv/bin/activate
```

---

## 📦 3. Cài đặt thư viện

Cài toàn bộ thư viện cần thiết:

```bash
pip install -r requirements.txt
```

Nếu chưa có driver MySQL:

```bash
pip install pymysql
```

---

## 🔐 4. Tạo file cấu hình môi trường `.env`

Tạo file `.env` trong thư mục gốc của project (cùng cấp với `config.py`), sau đó thêm nội dung:

```env
DATABASE_URL=mysql+pymysql://root:yourpassword@localhost/clinic_db
SECRET_KEY=your-secret-key
```

Lưu ý:

* Thay `yourpassword` bằng mật khẩu MySQL của bạn
* Không commit file `.env` lên GitHub

---

## 🗄️ 5. Tạo database trong MySQL

Mở MySQL Workbench và chạy:

```sql
CREATE DATABASE clinic_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

---

## 🧱 6. Khởi tạo bảng trong database

Thiết lập biến môi trường Flask:

```bash
$env:FLASK_APP="microblog.py"   # Windows
```

Sau đó chạy:

```bash
flask init-db
```

Nếu thành công sẽ hiển thị:

```
Database initialized.
```

---

## 📥 7. Thêm dữ liệu mẫu (seed data)

Chạy:

```bash
flask shell
```

Sau đó thêm dữ liệu (user, doctor, admin, appointment,...) bằng script seed đã chuẩn bị.

---

## ▶️ 8. Chạy ứng dụng

```bash
python microblog.py
```

Truy cập trình duyệt:

```
http://127.0.0.1:5000
```

---

## 🔍 9. Kiểm tra dữ liệu

### Cách 1: MySQL Workbench

* Vào `Schemas` → chọn `clinic_db`
* Mở `Tables`
* Click phải → **Select Rows**

### Cách 2: Flask Shell

```bash
flask shell
```

```python
User.query.all()
Doctor.query.all()
```

---

## ⚠️ Lưu ý quan trọng

* File `.env` không được đưa lên GitHub (vì chứa thông tin nhạy cảm)
* Nên tạo file `.env.example` để hướng dẫn người khác cấu hình
* Đảm bảo MySQL Server đang chạy trước khi kết nối

---

## 🎯 Tóm tắt các bước

1. Clone project
2. Tạo virtual environment
3. Cài dependencies
4. Tạo file `.env`
5. Tạo database MySQL
6. Chạy `flask init-db`
7. Seed dữ liệu
8. Chạy ứng dụng

---

## 🚀 Gợi ý nâng cao

* Tạo file `seed.py` để tự động thêm dữ liệu
* Sử dụng Docker để chạy cả project và database chỉ với một lệnh
* Triển khai lên server (AWS, Render, v.v.)

---

Chúc bạn triển khai thành công dự án 🎉
