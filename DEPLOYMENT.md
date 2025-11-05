# 🚀 Hướng Dẫn Triển Khai Hàng Loạt

Hướng dẫn triển khai ứng dụng theo dõi laptop lên nhiều máy tính nhân viên.

## 📋 Chuẩn Bị

### 1. Chọn Phiên Bản

**Basic Version** (`laptop_tracker.py`):
- ✅ Đơn giản, dễ setup
- ✅ Không cần API key
- ❌ Độ chính xác thấp (5-50km)
- 📍 Chỉ biết thành phố

**Advanced Version** (`laptop_tracker_advanced.py`):
- ✅ Độ chính xác cao (20-100m)
- ✅ Biết địa chỉ cụ thể
- ✅ Google Maps embed
- ❓ Cần Google API key (miễn phí)
- 📍 Biết đường, quận, phường

**Khuyến nghị:** Dùng Advanced nếu cần tracking chính xác vị trí.

### 2. Chuẩn Bị Package

1. **Tạo folder deployment:**
   ```
   laptop-tracker-deployment/
   ├── laptop_tracker.py (hoặc laptop_tracker_advanced.py)
   ├── config.json (đã cấu hình)
   ├── install_windows.bat (hoặc install_advanced.bat)
   ├── uninstall_windows.bat
   └── README.md
   ```

2. **Cấu hình config.json một lần:**
   ```json
   {
       "gmail_user": "tracking@company.com",
       "gmail_password": "xxxx xxxx xxxx xxxx",
       "recipient_email": "admin@company.com",
       "interval_hours": 24,
       "company_name": "Công ty ABC",
       "google_geolocation_api_key": "AIzaSyXXXXXX"
   }
   ```

   **Lưu ý:** Tất cả máy sẽ dùng chung config này.

3. **Test trên 1 máy trước:**
   - Cài đặt trên máy test
   - Kiểm tra email nhận được
   - Verify log file
   - Test qua 1 chu kỳ (24 giờ)

## 🔧 Phương Pháp Triển Khai

### Phương Pháp 1: USB Drive (Nhỏ lẻ, < 50 máy)

**Ưu điểm:**
- Đơn giản nhất
- Không cần network
- Phù hợp văn phòng nhỏ

**Các bước:**

1. **Copy toàn bộ folder lên USB**

2. **Trên mỗi máy nhân viên:**
   ```
   1. Cắm USB
   2. Copy folder vào C:\ProgramData\LaptopTracker\
   3. Click phải install_windows.bat
   4. Chọn "Run as Administrator"
   5. Đợi cài đặt xong
   6. Rút USB
   ```

3. **Kiểm tra:**
   - Mở Task Scheduler
   - Tìm task "LaptopTracker" hoặc "LaptopTrackerAdvanced"
   - Verify task đã chạy

**Thời gian:** ~5 phút/máy

### Phương Pháp 2: Network Share (Trung bình, 50-200 máy)

**Ưu điểm:**
- Deploy từ xa
- Không cần đi từng máy
- Có network share

**Chuẩn bị:**

1. **Tạo network share:**
   ```
   \\server\IT\LaptopTracker\
   ```

2. **Copy files vào share**

3. **Tạo deployment script:**

   File: `deploy_remote.bat`
   ```batch
   @echo off
   REM Remote deployment script

   net use Z: \\server\IT\LaptopTracker /persistent:no

   if not exist "C:\ProgramData\LaptopTracker" mkdir "C:\ProgramData\LaptopTracker"

   xcopy Z:\*.* C:\ProgramData\LaptopTracker\ /Y /E /I

   cd C:\ProgramData\LaptopTracker

   install_windows.bat

   net use Z: /delete

   echo Deployment completed!
   pause
   ```

4. **Chạy trên từng máy:**
   - Gửi email cho nhân viên
   - Hoặc remote desktop và chạy
   - Hoặc dùng Group Policy (xem Phương pháp 3)

**Thời gian:** ~2 phút/máy

### Phương Pháp 3: Active Directory Group Policy (Lớn, > 200 máy)

**Ưu điểm:**
- Tự động hoàn toàn
- Scale tốt
- Centralized management

**Yêu cầu:**
- Active Directory domain
- Quyền admin AD
- SYSVOL share

**Các bước:**

1. **Copy files vào SYSVOL:**
   ```
   \\domain.com\SYSVOL\domain.com\scripts\LaptopTracker\
   ```

2. **Tạo GPO:**
   - Mở Group Policy Management
   - Tạo GPO mới: "Deploy Laptop Tracker"
   - Link vào OU chứa computer objects

3. **Cấu hình GPO:**

   **Computer Configuration → Policies → Windows Settings → Scripts → Startup:**

   Script: `\\domain.com\SYSVOL\domain.com\scripts\LaptopTracker\install_windows.bat`

4. **Force update GPO:**
   ```
   gpupdate /force
   ```

5. **Verify:**
   - Khởi động lại máy client
   - Script sẽ tự động chạy
   - Kiểm tra Task Scheduler

**Thời gian:** Setup 1 lần, tất cả máy tự động cài khi reboot

### Phương Pháp 4: Remote Management Tools

**Sử dụng:**
- SCCM (System Center Configuration Manager)
- PDQ Deploy
- Ansible
- PowerShell Remoting

**Ví dụ với PowerShell Remoting:**

```powershell
# File: deploy_all.ps1

$computers = Get-Content "computers.txt"
$sourcePath = "\\server\IT\LaptopTracker"

foreach ($computer in $computers) {
    Write-Host "Deploying to $computer..."

    Invoke-Command -ComputerName $computer -ScriptBlock {
        param($source)

        # Create directory
        New-Item -Path "C:\ProgramData\LaptopTracker" -ItemType Directory -Force

        # Copy files
        Copy-Item -Path "$source\*" -Destination "C:\ProgramData\LaptopTracker\" -Recurse -Force

        # Install
        Start-Process -FilePath "C:\ProgramData\LaptopTracker\install_windows.bat" -Wait -WindowStyle Hidden

    } -ArgumentList $sourcePath

    Write-Host "✓ $computer completed"
}
```

**Chạy:**
```powershell
.\deploy_all.ps1
```

## 🎯 Chiến Lược Triển Khai

### Giai đoạn 1: Pilot (Thử nghiệm)

1. **Chọn 5-10 máy test:**
   - Các phòng ban khác nhau
   - Các vị trí khác nhau
   - Windows versions khác nhau

2. **Deploy và monitor 1 tuần:**
   - Kiểm tra email reports
   - Verify accuracy
   - Thu thập feedback
   - Fix issues

3. **Review và adjust:**
   - Cấu hình lại interval_hours nếu cần
   - Cải thiện email format
   - Fix bugs nếu có

### Giai đoạn 2: Phased Rollout (Từng đợt)

1. **Đợt 1:** 20% máy (1 phòng ban)
2. **Đợt 2:** 50% máy (2-3 phòng ban)
3. **Đợt 3:** 100% máy (toàn bộ)

**Giữa các đợt:**
- Monitor 3-5 ngày
- Fix issues
- Adjust configuration

### Giai đoạn 3: Full Deployment

- Deploy toàn bộ
- Setup monitoring dashboard
- Train IT support team

## 📊 Monitoring & Management

### 1. Email Reports

**Setup email filter:**
```
From: tracking@company.com
Subject: "Báo Cáo Laptop"
→ Label: Laptop Tracking
→ Auto-archive
```

**Dashboard (optional):**
- Tạo Google Sheet
- Import emails tự động (Google Apps Script)
- Visualize trên bản đồ

### 2. Centralized Logging

**Collect logs từ tất cả máy:**

```powershell
# Collect logs from all machines
$computers = Get-Content "computers.txt"

foreach ($computer in $computers) {
    $logPath = "\\$computer\C$\ProgramData\LaptopTracker\tracker.log"

    if (Test-Path $logPath) {
        Copy-Item $logPath -Destination ".\logs\$computer.log"
    }
}
```

### 3. Verify Installation

**Script kiểm tra tất cả máy:**

```powershell
# File: verify_all.ps1

$computers = Get-Content "computers.txt"

foreach ($computer in $computers) {
    Write-Host "Checking $computer..."

    $taskExists = Invoke-Command -ComputerName $computer -ScriptBlock {
        $task = Get-ScheduledTask -TaskName "LaptopTracker" -ErrorAction SilentlyContinue
        return ($task -ne $null)
    }

    if ($taskExists) {
        Write-Host "✓ $computer - Installed" -ForegroundColor Green
    } else {
        Write-Host "✗ $computer - NOT installed" -ForegroundColor Red
    }
}
```

## 🔒 Bảo Mật Khi Deploy

### 1. File Permissions

```batch
REM Set proper permissions on config.json
icacls C:\ProgramData\LaptopTracker\config.json /grant Administrators:F /inheritance:r
icacls C:\ProgramData\LaptopTracker\config.json /remove Users
```

### 2. Encrypted Config (Advanced)

Nếu cần bảo mật cao hơn, encrypt config.json:

```python
# encrypt_config.py
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

with open('config.json', 'rb') as f:
    data = f.read()

encrypted = cipher.encrypt(data)

with open('config.encrypted', 'wb') as f:
    f.write(encrypted)

# Lưu key an toàn
with open('key.key', 'wb') as f:
    f.write(key)
```

### 3. Không Commit Secrets

```bash
# .gitignore
config.json
*.log
key.key
```

## ❓ Troubleshooting

### Lỗi thường gặp khi deploy:

**1. Python not found:**
```
Giải pháp: Deploy Python trước:
- Sử dụng Python MSI installer
- Deploy qua GPO
- Hoặc sử dụng PyInstaller để tạo EXE standalone
```

**2. Task Scheduler fails:**
```
Giải pháp:
- Verify admin rights
- Check Task Scheduler service đang chạy
- Review Event Viewer logs
```

**3. Email not sending:**
```
Giải pháp:
- Verify config.json đã copy đúng
- Check firewall rules (port 587)
- Test Gmail credentials
```

**4. Location inaccurate:**
```
Giải pháp:
- Bật Windows Location Services
- Cấu hình Google API key
- Ensure WiFi is enabled
```

## 📈 Scale Considerations

### < 50 máy:
- USB deployment
- Manual installation
- Simple email monitoring

### 50-200 máy:
- Network share deployment
- Remote script execution
- Email filters + labels

### > 200 máy:
- Group Policy deployment
- Automated monitoring
- Centralized logging
- Dashboard/visualization

## 📞 Training IT Support

**Checklist cho IT Support:**

- [ ] Hiểu cách cài đặt basic
- [ ] Hiểu cách cài đặt advanced
- [ ] Biết troubleshoot Python issues
- [ ] Biết check Task Scheduler
- [ ] Biết verify email đang gửi
- [ ] Có quyền truy cập Gmail tracking account
- [ ] Biết uninstall khi cần
- [ ] Biết collect logs for debugging

**Tài liệu:**
- README.md (overview)
- GOOGLE_API_SETUP.md (API setup)
- DEPLOYMENT.md (this file)
- Log samples

---

## 📝 Checklist Deploy

**Pre-deployment:**
- [ ] Test trên 5-10 máy pilot
- [ ] Verify Gmail account setup
- [ ] Configure Google API (nếu dùng Advanced)
- [ ] Prepare deployment package
- [ ] Setup email filters
- [ ] Train IT support
- [ ] Communicate với nhân viên (nếu cần)

**During deployment:**
- [ ] Deploy theo phases
- [ ] Monitor email reports
- [ ] Collect feedback
- [ ] Fix issues ngay

**Post-deployment:**
- [ ] Verify tất cả máy đã cài
- [ ] Setup monitoring dashboard
- [ ] Schedule regular log review
- [ ] Plan cho updates

---

**Lưu ý quan trọng:**
- Luôn test trước khi deploy hàng loạt
- Có rollback plan
- Monitor actively trong tuần đầu
- Communicate rõ ràng với nhân viên về tracking policy
