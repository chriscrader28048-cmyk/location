"""
Test script for advanced laptop tracker - runs without sending email
"""

import json
from laptop_tracker_advanced import AdvancedLaptopTracker


def main():
    print("=" * 80)
    print("Employee Laptop Tracker - Advanced Test Mode")
    print("=" * 80)
    print()

    tracker = AdvancedLaptopTracker()

    print("🔍 Collecting system information with precise geolocation...")
    print()
    print("This may take a few seconds as we:")
    print("  1. Try Windows Location Services")
    print("  2. Scan nearby WiFi networks")
    print("  3. Query Google Geolocation API")
    print("  4. Get address from coordinates")
    print()

    info = tracker.collect_info()

    print("✓ Information collected successfully!")
    print()
    print("-" * 80)
    print("COLLECTED INFORMATION:")
    print("-" * 80)
    print()

    print(f"⏰ Timestamp: {info['timestamp']}")
    print()

    print("🌐 Network Information:")
    print(f"  Local IP:  {info['local_ip']}")
    print(f"  Public IP: {info['public_ip']}")
    print()

    print("📍 Location Information (PRECISE):")
    location = info['location']

    if location.get('lat') and location.get('lon'):
        accuracy = location.get('accuracy', 0)
        print(f"  ✓ Method:     {location.get('source', 'Unknown')}")
        print(f"  ✓ GPS:        {location.get('lat')}, {location.get('lon')}")

        if accuracy:
            if accuracy < 100:
                status = "🟢 VERY HIGH (< 100m)"
            elif accuracy < 1000:
                status = "🟡 GOOD (< 1km)"
            else:
                status = "🟠 MODERATE (> 1km)"
            print(f"  ✓ Accuracy:   ~{int(accuracy)} meters - {status}")

        print()
        print("  📮 Address:")
        if location.get('address'):
            addr = location['address']
            if addr.get('display_name'):
                print(f"    Full: {addr['display_name']}")
            print(f"    Road: {addr.get('road', 'N/A')}")
            print(f"    Area: {addr.get('suburb', 'N/A')}")
            print(f"    City: {addr.get('city', 'N/A')}")
            print(f"    State: {addr.get('state', 'N/A')}")
            print(f"    Country: {addr.get('country', 'N/A')}")
            print(f"    Postcode: {addr.get('postcode', 'N/A')}")
        else:
            print(f"    Country: {location.get('country', 'N/A')}")
            print(f"    City: {location.get('city', 'N/A')}")
            print(f"    Region: {location.get('region', 'N/A')}")

        print()
        print(f"  🗺️  Google Maps: {location.get('google_maps_url', 'N/A')}")

    else:
        print(f"  ✗ Location not available")
        if 'error' in location:
            print(f"    Error: {location['error']}")

    print()
    print("💻 System Information:")
    system = info['system']
    print(f"  Hostname:   {system.get('hostname', 'N/A')}")
    print(f"  Username:   {system.get('username', 'N/A')}")
    print(f"  OS:         {system.get('os', 'N/A')}")
    print(f"  OS Version: {system.get('os_release', 'N/A')}")
    print(f"  Machine:    {system.get('machine', 'N/A')}")
    print(f"  Processor:  {system.get('processor', 'N/A')}")
    print()

    print("-" * 80)
    print()

    # Save to JSON file for inspection
    output_file = "test_output_advanced.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=4, ensure_ascii=False)

    print(f"✓ Full data saved to: {output_file}")
    print()
    print("=" * 80)
    print("Test completed successfully!")
    print("=" * 80)
    print()
    print("📝 NOTES:")
    print()
    print("1. Location Accuracy:")
    print("   - Windows Location (if enabled): < 50m")
    print("   - Google Geolocation + WiFi: 20-100m")
    print("   - IP-based: 5-50km (city level)")
    print()
    print("2. To improve accuracy:")
    print("   - Enable Windows Location Services")
    print("   - Add Google Geolocation API key to config.json")
    print("   - Ensure WiFi is enabled (even if not connected)")
    print()
    print("3. No email was sent in test mode.")
    print("   To test email: python laptop_tracker_advanced.py")
    print()


if __name__ == "__main__":
    main()
