# Battery Notifier 🔋

A lightweight Windows tool that sends desktop notifications
when your battery is low, critical, or fully charged.

## Features
- Low (30%) and critical (10%) battery alerts
- "Battery full" alert to protect battery health
- Different notification sounds per alert
- Configurable thresholds

## Requirements
- Windows 10/11
- Python 3.8+

## Installation
git clone https://github.com/Basmala691/battery-notifier.git
cd battery-notifier
pip install -r requirements.txt

## Usage
python battery_notifier.py

## Configuration
Edit the constants at the top of the file:
LOW, CRITICAL, FULL, CHECK_INTERVAL

## License
MIT
