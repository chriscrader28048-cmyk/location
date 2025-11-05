"""
Test script for laptop tracker - runs without sending email
"""

import json
from laptop_tracker import LaptopTracker


def main():
    print("=" * 60)
    print("Employee Laptop Tracker - Test Mode")
    print("=" * 60)
    print()

    tracker = LaptopTracker()

    print("Collecting system information...")
    print()

    info = tracker.collect_info()

    print("✓ Information collected successfully!")
    print()
    print("-" * 60)
    print("COLLECTED INFORMATION:")
    print("-" * 60)
    print()

    print(f"Timestamp: {info['timestamp']}")
    print()

    print("Network Information:")
    print(f"  Local IP:  {info['local_ip']}")
    print(f"  Public IP: {info['public_ip']}")
    print()

    print("Location Information:")
    location = info['location']
    if 'error' not in location:
        print(f"  Country:  {location.get('country', 'N/A')}")
        print(f"  Region:   {location.get('region', 'N/A')}")
        print(f"  City:     {location.get('city', 'N/A')}")
        print(f"  Zip:      {location.get('zip', 'N/A')}")
        print(f"  Lat/Lon:  {location.get('lat', 'N/A')}, {location.get('lon', 'N/A')}")
        print(f"  Timezone: {location.get('timezone', 'N/A')}")
        print(f"  ISP:      {location.get('isp', 'N/A')}")
    else:
        print(f"  Error: {location['error']}")
    print()

    print("System Information:")
    system = info['system']
    print(f"  Hostname:   {system.get('hostname', 'N/A')}")
    print(f"  Username:   {system.get('username', 'N/A')}")
    print(f"  OS:         {system.get('os', 'N/A')}")
    print(f"  OS Version: {system.get('os_release', 'N/A')}")
    print(f"  Machine:    {system.get('machine', 'N/A')}")
    print(f"  Processor:  {system.get('processor', 'N/A')}")
    print()

    print("-" * 60)
    print()

    # Save to JSON file for inspection
    output_file = "test_output.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=4, ensure_ascii=False)

    print(f"✓ Full data saved to: {output_file}")
    print()
    print("Test completed successfully!")
    print()
    print("NOTE: No email was sent in test mode.")
    print("To test email sending, configure config.json and run:")
    print("  python laptop_tracker.py")
    print()


if __name__ == "__main__":
    main()
