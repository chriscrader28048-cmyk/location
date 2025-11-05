"""
Employee Laptop Tracker
Tracks laptop location, IP address, and system information
Automatically sends reports to configured email
"""

import socket
import platform
import requests
import smtplib
import json
import os
import sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import time
import logging

# Setup logging
log_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tracker.log')
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class LaptopTracker:
    def __init__(self, config_path='config.json'):
        """Initialize the tracker with configuration"""
        self.config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), config_path)
        self.config = self.load_config()

    def load_config(self):
        """Load configuration from JSON file"""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                logging.error(f"Config file not found: {self.config_path}")
                return {}
        except Exception as e:
            logging.error(f"Error loading config: {e}")
            return {}

    def get_local_ip(self):
        """Get local IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
            return local_ip
        except Exception as e:
            logging.error(f"Error getting local IP: {e}")
            return "N/A"

    def get_public_ip(self):
        """Get public IP address"""
        try:
            response = requests.get('https://api.ipify.org?format=json', timeout=10)
            return response.json()['ip']
        except Exception as e:
            logging.error(f"Error getting public IP: {e}")
            return "N/A"

    def get_location(self, ip):
        """Get location based on IP address"""
        try:
            # Using free IP geolocation API
            response = requests.get(f'http://ip-api.com/json/{ip}', timeout=10)
            data = response.json()

            if data['status'] == 'success':
                return {
                    'country': data.get('country', 'N/A'),
                    'region': data.get('regionName', 'N/A'),
                    'city': data.get('city', 'N/A'),
                    'zip': data.get('zip', 'N/A'),
                    'lat': data.get('lat', 'N/A'),
                    'lon': data.get('lon', 'N/A'),
                    'timezone': data.get('timezone', 'N/A'),
                    'isp': data.get('isp', 'N/A')
                }
            else:
                return {'error': 'Location not found'}
        except Exception as e:
            logging.error(f"Error getting location: {e}")
            return {'error': str(e)}

    def get_system_info(self):
        """Get system information"""
        try:
            return {
                'hostname': socket.gethostname(),
                'username': os.getenv('USERNAME') or os.getenv('USER'),
                'os': platform.system(),
                'os_version': platform.version(),
                'os_release': platform.release(),
                'machine': platform.machine(),
                'processor': platform.processor(),
            }
        except Exception as e:
            logging.error(f"Error getting system info: {e}")
            return {'error': str(e)}

    def collect_info(self):
        """Collect all tracking information"""
        logging.info("Collecting laptop information...")

        local_ip = self.get_local_ip()
        public_ip = self.get_public_ip()
        location = self.get_location(public_ip)
        system_info = self.get_system_info()

        info = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'local_ip': local_ip,
            'public_ip': public_ip,
            'location': location,
            'system': system_info
        }

        return info

    def format_email_body(self, info):
        """Format collected information into email body"""
        body = f"""
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; }}
        h2 {{ color: #333; }}
        table {{ border-collapse: collapse; width: 100%; margin: 10px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        .section {{ margin: 20px 0; }}
    </style>
</head>
<body>
    <h2>📍 Báo Cáo Theo Dõi Laptop Nhân Viên</h2>

    <div class="section">
        <h3>⏰ Thời Gian</h3>
        <p><strong>{info['timestamp']}</strong></p>
    </div>

    <div class="section">
        <h3>🌐 Thông Tin Mạng</h3>
        <table>
            <tr><th>Loại</th><th>Giá Trị</th></tr>
            <tr><td>IP Nội Bộ</td><td>{info['local_ip']}</td></tr>
            <tr><td>IP Công Khai</td><td>{info['public_ip']}</td></tr>
        </table>
    </div>

    <div class="section">
        <h3>📍 Vị Trí</h3>
        <table>
            <tr><th>Thông Tin</th><th>Giá Trị</th></tr>
            <tr><td>Quốc Gia</td><td>{info['location'].get('country', 'N/A')}</td></tr>
            <tr><td>Khu Vực</td><td>{info['location'].get('region', 'N/A')}</td></tr>
            <tr><td>Thành Phố</td><td>{info['location'].get('city', 'N/A')}</td></tr>
            <tr><td>Mã Bưu Điện</td><td>{info['location'].get('zip', 'N/A')}</td></tr>
            <tr><td>Tọa Độ</td><td>{info['location'].get('lat', 'N/A')}, {info['location'].get('lon', 'N/A')}</td></tr>
            <tr><td>Múi Giờ</td><td>{info['location'].get('timezone', 'N/A')}</td></tr>
            <tr><td>ISP</td><td>{info['location'].get('isp', 'N/A')}</td></tr>
        </table>
    </div>

    <div class="section">
        <h3>💻 Thông Tin Hệ Thống</h3>
        <table>
            <tr><th>Thông Tin</th><th>Giá Trị</th></tr>
            <tr><td>Tên Máy</td><td>{info['system'].get('hostname', 'N/A')}</td></tr>
            <tr><td>Người Dùng</td><td>{info['system'].get('username', 'N/A')}</td></tr>
            <tr><td>Hệ Điều Hành</td><td>{info['system'].get('os', 'N/A')}</td></tr>
            <tr><td>Phiên Bản OS</td><td>{info['system'].get('os_release', 'N/A')}</td></tr>
            <tr><td>Kiến Trúc</td><td>{info['system'].get('machine', 'N/A')}</td></tr>
            <tr><td>Bộ Xử Lý</td><td>{info['system'].get('processor', 'N/A')}</td></tr>
        </table>
    </div>

    <hr>
    <p style="color: #666; font-size: 12px;">
        Email này được gửi tự động từ hệ thống theo dõi laptop nhân viên.
    </p>
</body>
</html>
"""
        return body

    def send_email(self, info):
        """Send tracking information via email"""
        try:
            gmail_user = self.config.get('gmail_user')
            gmail_password = self.config.get('gmail_password')
            recipient_email = self.config.get('recipient_email')

            if not all([gmail_user, gmail_password, recipient_email]):
                logging.error("Email configuration is incomplete")
                return False

            msg = MIMEMultipart('alternative')
            msg['From'] = gmail_user
            msg['To'] = recipient_email
            msg['Subject'] = f"Báo Cáo Laptop - {info['system'].get('hostname', 'N/A')} - {info['timestamp']}"

            body = self.format_email_body(info)
            msg.attach(MIMEText(body, 'html'))

            # Connect to Gmail SMTP server
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(gmail_user, gmail_password)
            server.send_message(msg)
            server.quit()

            logging.info(f"Email sent successfully to {recipient_email}")
            return True

        except Exception as e:
            logging.error(f"Error sending email: {e}")
            return False

    def run_once(self):
        """Run tracking once"""
        try:
            info = self.collect_info()
            success = self.send_email(info)
            return success
        except Exception as e:
            logging.error(f"Error in run_once: {e}")
            return False

    def run_continuous(self):
        """Run tracking continuously at specified intervals"""
        interval_hours = self.config.get('interval_hours', 24)
        interval_seconds = interval_hours * 3600

        logging.info(f"Starting continuous tracking with {interval_hours} hour interval")

        while True:
            try:
                self.run_once()
                logging.info(f"Next report in {interval_hours} hours")
                time.sleep(interval_seconds)
            except Exception as e:
                logging.error(f"Error in continuous run: {e}")
                time.sleep(300)  # Wait 5 minutes before retry


def main():
    """Main entry point"""
    try:
        tracker = LaptopTracker()

        # Check if config exists
        if not os.path.exists(tracker.config_path):
            logging.error("Configuration file not found. Please create config.json")
            return

        # Run continuously
        tracker.run_continuous()

    except KeyboardInterrupt:
        logging.info("Tracker stopped by user")
    except Exception as e:
        logging.error(f"Fatal error: {e}")


if __name__ == "__main__":
    main()
