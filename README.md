# 📍 Hệ Thống Theo Dõi Laptop Nhân Viên

Ứng dụng tự động theo dõi vị trí và thông tin laptop nhân viên trong công ty, gửi báo cáo định kỳ qua email.

## 🎯 Hai Phiên Bản

### 📦 Basic Version - `laptop_tracker.py`
- ✅ Đơn giản, không cần API key
- ✅ Cài đặt nhanh chóng
- 📍 Độ chính xác: 5-50km (IP-based)
- 💡 Phù hợp: Tracking cấp thành phố, đơn vị nhỏ

### 🚀 Advanced Version - `laptop_tracker_advanced.py` (Khuyến nghị)
- ✅ Độ chính xác cao: **20-100 mét**
- ✅ Sử dụng Google Geolocation API + WiFi networks
- ✅ Hiển thị địa chỉ cụ thể, Google Maps embed
- ✅ Tự động fallback nếu không có API key
- 📍 Biết chính xác đường, phường, quận
- 💡 Phù hợp: Tracking chính xác vị trí

**Khuyến nghị:** Sử dụng Advanced Version để có độ chính xác tốt nhất.

### 📊 So Sánh

| Tính Năng | Basic | Advanced |
|-----------|-------|----------|
| Độ chính xác | 5-50km | 20-100m |
| Cần API key | ❌ Không | ✅ Có (miễn phí) |
| Địa chỉ cụ thể | ❌ | ✅ |
| Google Maps | ❌ | ✅ |
| WiFi scanning | ❌ | ✅ |
| Windows Location | ❌ | ✅ |
| Setup | Đơn giản | Trung bình |

## ✨ Tính Năng Chung

- ✅ **Tự động thu thập thông tin:**
  - Địa chỉ IP (nội bộ và công khai)
  - Vị trí địa lý (quốc gia, thành phố, tọa độ GPS)
  - Thông tin hệ thống (tên máy, người dùng, OS, CPU)
  - Nhà cung cấp dịch vụ Internet (ISP)

- ✅ **Tự động chạy khi khởi động Windows**
  - Chạy ngầm trong background
  - Không cần tương tác từ người dùng
  - Sử dụng Windows Task Scheduler

- ✅ **Gửi báo cáo tự động qua Gmail**
  - Email định dạng HTML đẹp mắt
  - Tần suất tùy chỉnh (mặc định 24 giờ)
  - Gửi đến email quản trị đã cấu hình

- ✅ **Dễ dàng triển khai**
  - Cài đặt đơn giản chỉ với 1 file BAT
  - Không cần cài đặt phức tạp
  - Hỗ trợ gỡ cài đặt dễ dàng

## 📋 Yêu Cầu Hệ Thống

- **Hệ điều hành:** Windows 7/8/10/11
- **Python:** 3.7 trở lên ([Tải Python](https://www.python.org/downloads/))
- **Quyền:** Administrator (chỉ khi cài đặt)
- **Internet:** Cần kết nối để gửi email và lấy vị trí

## ⚡ Quick Start

### Basic Version (Nhanh, 5 phút)
```bash
1. Copy config.json.example → config.json
2. Chỉnh sửa Gmail credentials
3. Run as Admin: install_windows.bat
4. Done!
```

### Advanced Version (Chính xác, 10 phút)
```bash
1. Copy config.json.example → config.json
2. Chỉnh sửa Gmail credentials
3. Setup Google API key (xem GOOGLE_API_SETUP.md)
4. Run as Admin: install_advanced.bat
5. Done!
```

---

## 🚀 Hướng Dẫn Cài Đặt Chi Tiết

### Bước 1: Chuẩn Bị Tài Khoản Gmail

1. **Tạo App Password cho Gmail:**
   - Truy cập: https://myaccount.google.com/security
   - Bật "2-Step Verification" (Xác thực 2 bước)
   - Vào "App passwords" (Mật khẩu ứng dụng)
   - Chọn "Mail" và "Windows Computer"
   - Sao chép mật khẩu ứng dụng 16 ký tự

2. **Hoặc bật "Less secure app access"** (Không khuyến khích):
   - Truy cập: https://myaccount.google.com/lesssecureapps
   - Bật tùy chọn này

### Bước 2: Cấu Hình

1. **Sao chép file cấu hình:**
   ```
   copy config.json.example config.json
   ```

2. **Chỉnh sửa `config.json`:**
   ```json
   {
       "gmail_user": "laptop-tracker@gmail.com",
       "gmail_password": "xxxx xxxx xxxx xxxx",
       "recipient_email": "admin@company.com",
       "interval_hours": 24,
       "company_name": "Công ty ABC"
   }
   ```

   **Giải thích các tham số:**
   - `gmail_user`: Email Gmail dùng để gửi báo cáo
   - `gmail_password`: Mật khẩu ứng dụng (App Password)
   - `recipient_email`: Email nhận báo cáo (có thể giống gmail_user)
   - `interval_hours`: Tần suất gửi báo cáo (tính bằng giờ)
   - `company_name`: Tên công ty (tùy chọn)

### Bước 3: Cài Đặt Python

1. Tải Python từ: https://www.python.org/downloads/
2. **QUAN TRỌNG:** Tick vào "Add Python to PATH" khi cài đặt
3. Kiểm tra cài đặt thành công:
   ```
   python --version
   ```

### Bước 4: Cài Đặt Ứng Dụng

1. **Click phải vào `install_windows.bat`**
2. **Chọn "Run as Administrator" (Chạy với quyền quản trị)**
3. Script sẽ tự động:
   - Kiểm tra Python
   - Cài đặt thư viện cần thiết
   - Tạo Task Scheduler entry
   - Khởi động dịch vụ

**Xong! Ứng dụng đã được cài đặt và sẽ tự động chạy.**

## 🧪 Kiểm Tra Hoạt Động

### Test 1: Kiểm tra thu thập thông tin (không gửi email)

```bash
python test_tracker.py
```

Kết quả sẽ hiển thị:
- IP nội bộ và công khai
- Vị trí địa lý
- Thông tin hệ thống
- File `test_output.json` chứa dữ liệu chi tiết

### Test 2: Gửi email thử nghiệm

**Click đúp vào `run_manual.bat`**

Kiểm tra:
1. Email đã được gửi thành công
2. File `tracker.log` có thông tin gửi email
3. Email nhận được có đầy đủ thông tin

## 📂 Cấu Trúc Project

```
employee-laptop-tracker/
│
├── laptop_tracker.py          # Code chính của ứng dụng
├── test_tracker.py            # Script kiểm tra (không gửi email)
│
├── config.json.example        # File cấu hình mẫu
├── config.json               # File cấu hình thực tế (cần tạo)
├── requirements.txt          # Danh sách thư viện Python
│
├── install_windows.bat       # Script cài đặt cho Windows
├── uninstall_windows.bat     # Script gỡ cài đặt
├── run_manual.bat            # Chạy thử thủ công
│
├── tracker.log              # File log (tự động tạo)
├── test_output.json         # Kết quả test (tự động tạo)
│
└── README.md                # File hướng dẫn này
```

## 🔧 Quản Lý

### Xem Log

File `tracker.log` chứa toàn bộ hoạt động của ứng dụng:

```bash
notepad tracker.log
```

### Kiểm tra Task Scheduler

1. Mở Task Scheduler (Tìm kiếm "Task Scheduler")
2. Tìm task "LaptopTracker"
3. Click phải → Properties để xem cấu hình

### Gỡ Cài Đặt

1. **Click phải vào `uninstall_windows.bat`**
2. **Chọn "Run as Administrator"**
3. Task Scheduler entry sẽ bị xóa

**Lưu ý:** File cấu hình và log KHÔNG bị xóa tự động.

## ⚙️ Tùy Chỉnh

### Thay đổi tần suất gửi báo cáo

Chỉnh sửa `config.json`:

```json
{
    "interval_hours": 12  // Gửi mỗi 12 giờ
}
```

Sau đó khởi động lại task:

```bash
schtasks /end /tn "LaptopTracker"
schtasks /run /tn "LaptopTracker"
```

### Chạy ở chế độ ẩn hoàn toàn

Task đã được cấu hình sử dụng `pythonw.exe` (không hiển thị cửa sổ console).

## 🔒 Bảo Mật

### Quan Trọng:

1. **Bảo mật file `config.json`:**
   - Chứa mật khẩu email
   - Không chia sẻ file này
   - Sử dụng App Password thay vì mật khẩu Gmail chính

2. **Quyền riêng tư:**
   - Ứng dụng này chỉ nên dùng cho laptop công ty
   - Thông báo nhân viên về việc theo dõi
   - Tuân thủ luật bảo vệ dữ liệu cá nhân

3. **Mã hóa (nâng cao):**
   - Nên mã hóa file config.json
   - Sử dụng VPN/SSL cho kết nối
   - Lưu log an toàn

## 🐛 Khắc Phục Sự Cố

### Lỗi: "Python is not installed or not in PATH"

**Giải pháp:**
1. Gỡ cài đặt Python
2. Cài đặt lại và **nhớ tick "Add Python to PATH"**
3. Khởi động lại máy tính

### Lỗi: "Error sending email"

**Giải pháp:**

1. **Kiểm tra config.json:**
   - Email và mật khẩu đúng chưa?
   - Có sử dụng App Password không?

2. **Kiểm tra tài khoản Gmail:**
   - 2-Step Verification đã bật chưa?
   - App Password đã tạo chưa?
   - Hoặc "Less secure app access" đã bật chưa?

3. **Kiểm tra firewall:**
   - Firewall có chặn port 587 không?
   - Thử tắt firewall tạm thời để test

### Lỗi: "Location not found"

**Nguyên nhân:** API geolocation không khả dụng hoặc IP local.

**Giải pháp:**
- Kết nối Internet công cộng (không phải IP nội bộ)
- API ip-api.com miễn phí có giới hạn 45 request/phút

### Task không chạy tự động

**Giải pháp:**

1. **Kiểm tra Task Scheduler:**
   ```
   schtasks /query /tn "LaptopTracker" /fo LIST /v
   ```

2. **Xóa và tạo lại task:**
   ```bash
   # Chạy uninstall_windows.bat với quyền Admin
   # Sau đó chạy install_windows.bat với quyền Admin
   ```

3. **Kiểm tra quyền:**
   - Task phải chạy với quyền SYSTEM hoặc Administrator

## 📊 Mẫu Email Báo Cáo

Email gửi đi sẽ có dạng:

```
Subject: Báo Cáo Laptop - DESKTOP-ABC123 - 2024-01-15 10:30:00

📍 Báo Cáo Theo Dõi Laptop Nhân Viên

⏰ Thời Gian
2024-01-15 10:30:00

🌐 Thông Tin Mạng
IP Nội Bộ:  192.168.1.100
IP Công Khai: 123.45.67.89

📍 Vị Trí
Quốc Gia:    Vietnam
Khu Vực:     Ho Chi Minh
Thành Phố:   Ho Chi Minh City
Tọa Độ:      10.8231, 106.6297
ISP:         Viettel

💻 Thông Tin Hệ Thống
Tên Máy:     DESKTOP-ABC123
Người Dùng:  nguyen.van.a
Hệ Điều Hành: Windows 10
```

## 🚀 Triển Khai Hàng Loạt

### Cho nhiều máy tính:

1. **Tạo package triển khai:**
   - Copy toàn bộ folder
   - Cấu hình config.json sẵn
   - Tạo USB/Network share

2. **Script triển khai tự động:**
   - Sử dụng Group Policy (AD)
   - Hoặc remote deployment tool
   - Hoặc gửi USB cho từng nhân viên

3. **Chạy silent install:**
   ```batch
   install_windows.bat
   ```

## 📞 Hỗ Trợ

### Vấn đề thường gặp:

- **Email không gửi được:** Kiểm tra App Password và firewall
- **Location sai:** IP nội bộ không có location chính xác
- **Task không chạy:** Kiểm tra quyền và Python PATH

### File log quan trọng:

- `tracker.log` - Log hoạt động ứng dụng
- Task Scheduler → LaptopTracker → History

## 📝 Changelog

### Version 1.0.0 (2024-01-15)

- ✅ Phiên bản đầu tiên
- ✅ Thu thập IP, location, system info
- ✅ Tự động gửi email qua Gmail
- ✅ Tự động chạy khi startup Windows
- ✅ Script cài đặt/gỡ cài đặt đơn giản

## ⚖️ Giấy Phép & Trách Nhiệm

- Ứng dụng này chỉ dành cho mục đích quản lý tài sản IT trong công ty
- Cần có sự đồng ý của nhân viên trước khi triển khai
- Tuân thủ luật bảo vệ dữ liệu cá nhân tại Việt Nam
- Sử dụng có trách nhiệm và hợp pháp

## 🙏 Credits

Phát triển bởi Claude Code cho mục đích quản lý laptop công ty.

---

**Lưu ý quan trọng:**
- Ứng dụng này phải được triển khai với sự đồng ý của nhân viên
- Chỉ sử dụng cho laptop/thiết bị của công ty
- Tuân thủ các quy định về bảo vệ dữ liệu cá nhân
