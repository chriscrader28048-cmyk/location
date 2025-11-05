# 🗺️ Hướng Dẫn Cấu Hình Google Geolocation API

Để sử dụng tính năng định vị chính xác với Google Geolocation API, bạn cần tạo API key miễn phí.

## ✨ Tại Sao Cần Google Geolocation API?

- **Độ chính xác cao:** 20-100 mét (so với 5-50km của IP-based)
- **Sử dụng WiFi networks:** Không cần GPS, chỉ cần WiFi bật
- **Miễn phí:** 40,000 requests/tháng (hơn đủ cho tracking)

## 📋 Các Bước Cấu Hình

### Bước 1: Tạo Google Cloud Project

1. **Truy cập Google Cloud Console:**
   - Vào: https://console.cloud.google.com/

2. **Đăng nhập** với tài khoản Google

3. **Tạo Project mới:**
   - Click vào dropdown "Select a project" ở đầu trang
   - Click "New Project"
   - Đặt tên: `Laptop Tracker` (hoặc tên bạn muốn)
   - Click "Create"

### Bước 2: Bật Geolocation API

1. **Vào API Library:**
   - Sidebar → "APIs & Services" → "Library"
   - Hoặc link: https://console.cloud.google.com/apis/library

2. **Tìm và bật API:**
   - Tìm kiếm: `Geolocation API`
   - Click vào "Geolocation API"
   - Click nút **"Enable"** (Bật)

### Bước 3: Tạo API Key

1. **Vào Credentials:**
   - Sidebar → "APIs & Services" → "Credentials"
   - Hoặc link: https://console.cloud.google.com/apis/credentials

2. **Tạo API Key:**
   - Click "Create Credentials" ở đầu trang
   - Chọn "API key"
   - API key sẽ được tạo tự động

3. **Sao chép API Key:**
   - Một popup hiển thị API key
   - **Copy API key** (dạng: `AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX`)
   - Lưu lại an toàn

### Bước 4: (Khuyến nghị) Hạn Chế API Key

Để bảo mật, nên hạn chế API key:

1. **Click vào API key vừa tạo**

2. **API restrictions:**
   - Chọn "Restrict key"
   - Tick chỉ: ✅ **Geolocation API**

3. **Application restrictions** (tùy chọn):
   - Nếu muốn giới hạn theo IP:
     - Chọn "IP addresses"
     - Thêm IP của server/máy tracking

4. **Click "Save"**

### Bước 5: Cấu Hình vào Project

1. **Mở file `config.json`**

2. **Thêm API key:**
   ```json
   {
       "gmail_user": "your-email@gmail.com",
       "gmail_password": "your-app-password",
       "recipient_email": "admin@company.com",
       "interval_hours": 24,
       "company_name": "Công ty ABC",
       "google_geolocation_api_key": "AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
   }
   ```

3. **Save file**

### Bước 6: Test

Chạy test để kiểm tra:

```bash
python test_advanced_tracker.py
```

Bạn sẽ thấy:
```
✓ Method:     Google Geolocation API
✓ GPS:        10.7756, 106.7019
✓ Accuracy:   ~45 meters - 🟢 VERY HIGH (< 100m)
```

## 💰 Chi Phí

### Miễn Phí:
- **40,000 requests/tháng** (Free tier)
- Với interval 24 giờ: ~30 requests/tháng (HOÀN TOÀN MIỄN PHÍ)

### Sau khi vượt:
- $5 per 1000 requests
- Nhưng bạn có thể set quota limit để không bị tính phí

## 🔒 Bảo Mật API Key

### Quan Trọng:

1. **KHÔNG commit API key lên Git:**
   ```bash
   # Thêm vào .gitignore
   config.json
   ```

2. **Hạn chế API key:**
   - Chỉ cho phép Geolocation API
   - Giới hạn theo IP nếu có thể

3. **Monitor usage:**
   - Vào Cloud Console → "APIs & Services" → "Dashboard"
   - Kiểm tra số lượng requests

4. **Set quota limit:**
   - Vào "APIs & Services" → "Geolocation API" → "Quotas"
   - Set limit: 50 requests/day (đủ cho tracking)

## 🚀 Kết Quả Kỳ Vọng

### Không có Google API (IP-based):
```
IP Geolocation
Accuracy: ~5,000 meters
City: Ho Chi Minh City
(Chỉ biết thành phố)
```

### Có Google API + WiFi:
```
Google Geolocation API
Accuracy: ~45 meters
Address: 123 Nguyễn Văn Linh, Tân Phú, Quận 7
GPS: 10.7756, 106.7019
(Biết chính xác địa chỉ)
```

## ❓ Troubleshooting

### Lỗi: "API key not valid"

**Giải pháp:**
1. Kiểm tra API key đã copy đúng chưa
2. Đảm bảo đã bật Geolocation API
3. Đợi 1-2 phút sau khi tạo API key

### Lỗi: "Billing must be enabled"

**Giải pháp:**
1. Vào Cloud Console → "Billing"
2. Link credit card (KHÔNG bị charge nếu dưới 40k requests)
3. Google chỉ yêu cầu để verify

### Lỗi: "Quota exceeded"

**Giải pháp:**
1. Kiểm tra usage: Cloud Console → Dashboard
2. Tăng interval_hours trong config.json
3. Hoặc nâng quota limit

## 📱 Alternative: Không dùng Google API

Nếu không muốn dùng Google API, ứng dụng vẫn hoạt động với:

1. **Windows Location Services** (nếu có GPS)
2. **IP Geolocation** (độ chính xác thấp hơn)

Chỉ cần bỏ trống hoặc không thêm `google_geolocation_api_key` trong config.json.

---

## 📞 Liên Hệ / Hỗ Trợ

Nếu gặp vấn đề khi setup Google API:
- Kiểm tra logs: `tracker.log`
- Chạy test: `python test_advanced_tracker.py`
- Xem Cloud Console logs để debug

**Lưu ý:** Setup này hoàn toàn miễn phí và hợp lệ cho mục đích tracking nội bộ công ty.
