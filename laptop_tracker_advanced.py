"""
Employee Laptop Tracker - Advanced Version
Sử dụng Google Geolocation API và Windows Location Services để định vị chính xác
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
import subprocess

# Setup logging
log_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tracker.log')
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class AdvancedLaptopTracker:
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

    def get_wifi_networks(self):
        """Get nearby WiFi networks on Windows"""
        try:
            if platform.system() != 'Windows':
                return []

            # Run netsh command to get WiFi networks
            result = subprocess.run(
                ['netsh', 'wlan', 'show', 'networks', 'mode=Bssid'],
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode != 0:
                return []

            networks = []
            lines = result.stdout.split('\n')
            current_ssid = None

            for line in lines:
                line = line.strip()

                if 'SSID' in line and 'BSSID' not in line:
                    parts = line.split(':', 1)
                    if len(parts) == 2:
                        current_ssid = parts[1].strip()

                elif 'BSSID' in line and current_ssid:
                    parts = line.split(':', 1)
                    if len(parts) == 2:
                        bssid = parts[1].strip()
                        # Get signal strength from next lines
                        signal = None

                        # Look for signal in nearby lines
                        try:
                            idx = lines.index(line)
                            for i in range(idx, min(idx + 5, len(lines))):
                                if 'Signal' in lines[i]:
                                    signal_line = lines[i].split(':', 1)
                                    if len(signal_line) == 2:
                                        signal_str = signal_line[1].strip().rstrip('%')
                                        signal = int(signal_str)
                                        break
                        except:
                            pass

                        if bssid and bssid != '':
                            networks.append({
                                'macAddress': bssid,
                                'signalStrength': signal or -70,
                                'ssid': current_ssid
                            })

            # Limit to top 10 strongest signals
            networks = sorted(networks, key=lambda x: x['signalStrength'], reverse=True)[:10]

            logging.info(f"Found {len(networks)} WiFi networks")
            return networks

        except Exception as e:
            logging.error(f"Error getting WiFi networks: {e}")
            return []

    def get_windows_location(self):
        """Get location from Windows Location Services"""
        try:
            if platform.system() != 'Windows':
                return None

            # Try using PowerShell to get Windows Location
            ps_script = """
            Add-Type -AssemblyName System.Device
            $GeoCoordinateWatcher = New-Object System.Device.Location.GeoCoordinateWatcher
            $GeoCoordinateWatcher.Start()
            Start-Sleep -Milliseconds 3000
            $coord = $GeoCoordinateWatcher.Position.Location
            if ($coord.IsUnknown) {
                Write-Output "UNKNOWN"
            } else {
                Write-Output "$($coord.Latitude),$($coord.Longitude),$($coord.HorizontalAccuracy)"
            }
            $GeoCoordinateWatcher.Stop()
            """

            result = subprocess.run(
                ['powershell', '-Command', ps_script],
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode == 0:
                output = result.stdout.strip()
                if output != "UNKNOWN" and output:
                    parts = output.split(',')
                    if len(parts) >= 2:
                        return {
                            'source': 'Windows Location Services',
                            'lat': float(parts[0]),
                            'lon': float(parts[1]),
                            'accuracy': float(parts[2]) if len(parts) > 2 else None
                        }

            return None

        except Exception as e:
            logging.error(f"Error getting Windows location: {e}")
            return None

    def get_google_geolocation(self, wifi_networks):
        """Get precise location using Google Geolocation API"""
        try:
            google_api_key = self.config.get('google_geolocation_api_key')

            if not google_api_key or google_api_key == 'YOUR_GOOGLE_API_KEY':
                logging.warning("Google Geolocation API key not configured")
                return None

            if not wifi_networks:
                logging.warning("No WiFi networks available for geolocation")
                return None

            url = f'https://www.googleapis.com/geolocation/v1/geolocate?key={google_api_key}'

            payload = {
                'considerIp': True,
                'wifiAccessPoints': wifi_networks
            }

            response = requests.post(url, json=payload, timeout=10)

            if response.status_code == 200:
                data = response.json()
                location = data.get('location', {})
                accuracy = data.get('accuracy', 0)

                logging.info(f"Google Geolocation: {location.get('lat')}, {location.get('lng')} (accuracy: {accuracy}m)")

                return {
                    'source': 'Google Geolocation API',
                    'lat': location.get('lat'),
                    'lon': location.get('lng'),
                    'accuracy': accuracy
                }
            else:
                logging.error(f"Google Geolocation API error: {response.status_code} - {response.text}")
                return None

        except Exception as e:
            logging.error(f"Error using Google Geolocation API: {e}")
            return None

    def get_location_from_ip(self, ip):
        """Get location based on IP address (fallback method)"""
        try:
            response = requests.get(f'http://ip-api.com/json/{ip}', timeout=10)
            data = response.json()

            if data['status'] == 'success':
                return {
                    'source': 'IP Geolocation',
                    'country': data.get('country', 'N/A'),
                    'region': data.get('regionName', 'N/A'),
                    'city': data.get('city', 'N/A'),
                    'zip': data.get('zip', 'N/A'),
                    'lat': data.get('lat', 'N/A'),
                    'lon': data.get('lon', 'N/A'),
                    'timezone': data.get('timezone', 'N/A'),
                    'isp': data.get('isp', 'N/A'),
                    'accuracy': 5000  # IP-based is typically 5km+ accuracy
                }
            else:
                return {'error': 'Location not found'}
        except Exception as e:
            logging.error(f"Error getting location from IP: {e}")
            return {'error': str(e)}

    def get_address_from_coordinates(self, lat, lon):
        """Get address from coordinates using reverse geocoding"""
        try:
            # Using Nominatim (OpenStreetMap) - free, no API key needed
            url = f'https://nominatim.openstreetmap.org/reverse'
            params = {
                'lat': lat,
                'lon': lon,
                'format': 'json',
                'addressdetails': 1
            }
            headers = {
                'User-Agent': 'LaptopTracker/1.0'
            }

            response = requests.get(url, params=params, headers=headers, timeout=10)

            if response.status_code == 200:
                data = response.json()
                address = data.get('address', {})

                return {
                    'display_name': data.get('display_name', 'N/A'),
                    'road': address.get('road', 'N/A'),
                    'suburb': address.get('suburb', 'N/A'),
                    'city': address.get('city', address.get('town', address.get('village', 'N/A'))),
                    'state': address.get('state', 'N/A'),
                    'country': address.get('country', 'N/A'),
                    'postcode': address.get('postcode', 'N/A')
                }

            return None

        except Exception as e:
            logging.error(f"Error reverse geocoding: {e}")
            return None

    def get_precise_location(self):
        """Get most precise location using multiple methods"""
        location = {
            'method_used': 'Unknown',
            'lat': None,
            'lon': None,
            'accuracy': None,
            'address': {}
        }

        # Method 1: Try Windows Location Services (most accurate if enabled)
        logging.info("Trying Windows Location Services...")
        windows_loc = self.get_windows_location()
        if windows_loc and windows_loc.get('lat') and windows_loc.get('lon'):
            location.update(windows_loc)
            logging.info(f"✓ Windows Location: {windows_loc}")

        # Method 2: Try Google Geolocation API with WiFi (very accurate)
        if not location.get('lat'):
            logging.info("Trying Google Geolocation API...")
            wifi_networks = self.get_wifi_networks()
            if wifi_networks:
                google_loc = self.get_google_geolocation(wifi_networks)
                if google_loc and google_loc.get('lat'):
                    location.update(google_loc)
                    logging.info(f"✓ Google Geolocation: {google_loc}")

        # Method 3: Fallback to IP geolocation (least accurate)
        if not location.get('lat'):
            logging.info("Falling back to IP geolocation...")
            public_ip = self.get_public_ip()
            ip_loc = self.get_location_from_ip(public_ip)
            if not ip_loc.get('error'):
                location.update(ip_loc)
                logging.info(f"✓ IP Geolocation: {ip_loc}")

        # Get human-readable address from coordinates
        if location.get('lat') and location.get('lon'):
            address = self.get_address_from_coordinates(location['lat'], location['lon'])
            if address:
                location['address'] = address
                location['country'] = address.get('country', location.get('country', 'N/A'))
                location['city'] = address.get('city', location.get('city', 'N/A'))
                location['state'] = address.get('state', location.get('region', 'N/A'))

        # Add Google Maps link
        if location.get('lat') and location.get('lon'):
            location['google_maps_url'] = f"https://www.google.com/maps?q={location['lat']},{location['lon']}"

        return location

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
        logging.info("=" * 60)
        logging.info("Starting advanced location tracking...")
        logging.info("=" * 60)

        local_ip = self.get_local_ip()
        public_ip = self.get_public_ip()
        location = self.get_precise_location()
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
        loc = info['location']

        # Location accuracy badge
        accuracy = loc.get('accuracy', 0)
        if accuracy and accuracy < 100:
            accuracy_badge = f'<span style="background: #4CAF50; color: white; padding: 2px 8px; border-radius: 3px;">Độ chính xác cao: ~{int(accuracy)}m</span>'
        elif accuracy and accuracy < 1000:
            accuracy_badge = f'<span style="background: #FF9800; color: white; padding: 2px 8px; border-radius: 3px;">Độ chính xác trung bình: ~{int(accuracy)}m</span>'
        else:
            accuracy_badge = f'<span style="background: #f44336; color: white; padding: 2px 8px; border-radius: 3px;">Độ chính xác thấp: ~{int(accuracy) if accuracy else "N/A"}m</span>'

        # Google Maps embed
        maps_embed = ""
        if loc.get('lat') and loc.get('lon'):
            maps_embed = f'''
            <div class="section">
                <h3>🗺️ Bản Đồ Vị Trí</h3>
                <iframe
                    width="100%"
                    height="400"
                    frameborder="0"
                    style="border:0"
                    src="https://www.google.com/maps?q={loc['lat']},{loc['lon']}&output=embed&z=15"
                    allowfullscreen>
                </iframe>
                <p><a href="{loc.get('google_maps_url', '#')}" target="_blank">🔗 Mở trong Google Maps</a></p>
            </div>
            '''

        body = f"""
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h2 {{ color: #333; }}
        h3 {{ color: #666; margin-top: 20px; }}
        table {{ border-collapse: collapse; width: 100%; margin: 10px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        .section {{ margin: 20px 0; background: #f9f9f9; padding: 15px; border-radius: 5px; }}
        .highlight {{ background: #ffffcc; padding: 2px 5px; }}
        .badge {{ display: inline-block; margin: 5px 0; }}
    </style>
</head>
<body>
    <h2>📍 Báo Cáo Theo Dõi Laptop Nhân Viên (Advanced)</h2>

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
        <h3>📍 Vị Trí Chính Xác</h3>
        <div class="badge">{accuracy_badge}</div>
        <p><strong>Phương thức:</strong> <span class="highlight">{loc.get('source', 'Unknown')}</span></p>

        <table>
            <tr><th>Thông Tin</th><th>Giá Trị</th></tr>
            <tr><td>Tọa Độ GPS</td><td><strong>{loc.get('lat', 'N/A')}, {loc.get('lon', 'N/A')}</strong></td></tr>
            <tr><td>Độ Chính Xác</td><td>{int(accuracy) if accuracy else 'N/A'} mét</td></tr>
            <tr><td>Địa Chỉ Đầy Đủ</td><td>{loc.get('address', {}).get('display_name', 'N/A')}</td></tr>
            <tr><td>Đường</td><td>{loc.get('address', {}).get('road', 'N/A')}</td></tr>
            <tr><td>Quận/Huyện</td><td>{loc.get('address', {}).get('suburb', 'N/A')}</td></tr>
            <tr><td>Thành Phố</td><td>{loc.get('city', loc.get('address', {}).get('city', 'N/A'))}</td></tr>
            <tr><td>Tỉnh/Thành</td><td>{loc.get('state', loc.get('region', 'N/A'))}</td></tr>
            <tr><td>Quốc Gia</td><td>{loc.get('country', 'N/A')}</td></tr>
            <tr><td>Mã Bưu Điện</td><td>{loc.get('address', {}).get('postcode', loc.get('zip', 'N/A'))}</td></tr>
            <tr><td>Múi Giờ</td><td>{loc.get('timezone', 'N/A')}</td></tr>
            <tr><td>ISP</td><td>{loc.get('isp', 'N/A')}</td></tr>
        </table>
    </div>

    {maps_embed}

    <div class="section">
        <h3>💻 Thông Tin Hệ Thống</h3>
        <table>
            <tr><th>Thông Tin</th><th>Giá Trị</th></tr>
            <tr><td>Tên Máy</td><td><strong>{info['system'].get('hostname', 'N/A')}</strong></td></tr>
            <tr><td>Người Dùng</td><td><strong>{info['system'].get('username', 'N/A')}</strong></td></tr>
            <tr><td>Hệ Điều Hành</td><td>{info['system'].get('os', 'N/A')}</td></tr>
            <tr><td>Phiên Bản OS</td><td>{info['system'].get('os_release', 'N/A')}</td></tr>
            <tr><td>Kiến Trúc</td><td>{info['system'].get('machine', 'N/A')}</td></tr>
            <tr><td>Bộ Xử Lý</td><td>{info['system'].get('processor', 'N/A')}</td></tr>
        </table>
    </div>

    <hr>
    <p style="color: #666; font-size: 12px;">
        Email này được gửi tự động từ hệ thống theo dõi laptop nhân viên (Advanced Geolocation).<br>
        Phương thức định vị: {loc.get('source', 'Unknown')}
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

            # Add accuracy info to subject
            accuracy = info['location'].get('accuracy', 0)
            accuracy_text = f"±{int(accuracy)}m" if accuracy and accuracy < 1000 else ""

            msg['Subject'] = f"📍 Báo Cáo Laptop - {info['system'].get('hostname', 'N/A')} {accuracy_text} - {info['timestamp']}"

            body = self.format_email_body(info)
            msg.attach(MIMEText(body, 'html'))

            # Connect to Gmail SMTP server
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(gmail_user, gmail_password)
            server.send_message(msg)
            server.quit()

            logging.info(f"✓ Email sent successfully to {recipient_email}")
            return True

        except Exception as e:
            logging.error(f"✗ Error sending email: {e}")
            return False

    def run_once(self):
        """Run tracking once"""
        try:
            info = self.collect_info()
            success = self.send_email(info)
            logging.info("=" * 60)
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
        tracker = AdvancedLaptopTracker()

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
