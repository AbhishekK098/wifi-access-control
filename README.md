# Wi-Fi Network Access Monitor

## Overview

Wi-Fi Network Access Monitor is a Python-based cybersecurity project designed to discover devices connected to a local network, maintain a trusted inventory of known devices, and detect unauthorized or unknown devices joining the network.

The project uses ARP-based network scanning to identify active hosts and compares discovered devices against a baseline inventory. Any new or unrecognized device is flagged and logged for security monitoring purposes.

This project demonstrates practical cybersecurity concepts including asset discovery, network monitoring, device inventory management, unauthorized device detection, and security event logging.

---

## Features

### Network Discovery

* Scans the local network using ARP requests.
* Identifies active devices on the network.
* Retrieves IP and MAC addresses.

### Device Inventory Management

* Stores trusted devices in a baseline inventory.
* Maintains device records in JSON format.
* Allows comparison between current and previous network states.

### Unauthorized Device Detection

* Detects newly connected devices.
* Compares live scan results against the baseline inventory.
* Flags unknown devices for investigation.

### Security Logging

* Records monitoring activities.
* Logs newly detected devices.
* Creates security-relevant audit records.

---

## Project Structure

```text
wifi-network-monitor/
│
├── scanner.py              # Network discovery and ARP scanning
├── inventory.py            # Inventory storage and retrieval
├── detector.py             # Device comparison and detection logic
├── monitor.py              # Main monitoring workflow
├── alerts.py               # Logging and alert generation
│
├── data/
│   ├── known_devices.json  # Baseline inventory
│   └── reports/            # Future report exports
│
├── logs/
│   └── monitor.log         # Security event logs
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python 3
* Scapy
* JSON
* Logging Module
* Linux (Ubuntu)
* Git & GitHub

---

## How It Works

### Step 1: Network Scan

The scanner sends ARP broadcast requests across the local subnet and collects responses from active devices.

### Step 2: Device Enumeration

For each responding host, the system extracts:

* IP Address
* MAC Address

### Step 3: Inventory Creation

Discovered devices are stored in a trusted baseline inventory:

```json
[
    {
        "ip": "192.168.1.10",
        "mac": "AA:BB:CC:DD:EE:FF"
    }
]
```

### Step 4: Monitoring

A new scan is performed and compared against the baseline inventory.

### Step 5: Detection

Devices not found in the inventory are classified as unauthorized or unknown devices.

### Step 6: Logging

Detected devices are logged for future review and auditing.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Abhishek098/wifi-access-control.git
cd wifi-access-control
```

### Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install scapy
```

---

## Usage

### Create Baseline Inventory

```bash
sudo /home/<user>/venv/bin/python scanner.py
```

This will:

* Scan the network
* Discover devices
* Save the baseline inventory

### Run Monitoring

```bash
sudo /home/<user>/venv/bin/python monitor.py
```

Example Output:

```text
Running Monitoring Scan

Detection Results
==================================================

Unauthorized devices detected:

IP : 192.168.1.12
MAC : C2:30:47:E4:54:6D

IP : 192.168.1.4
MAC : 9A:E7:C5:A0:C9:37
```

---

## Security Concepts Demonstrated

* Asset Discovery
* Network Enumeration
* ARP Scanning
* Device Identification
* Inventory Management
* Security Monitoring
* Event Logging
* Unauthorized Device Detection

---

## Future Enhancements

Planned improvements include:

* CSV Report Export
* Vendor Lookup using MAC OUI
* Device Classification
* Scheduled Monitoring
* Email Alerts
* Webhook Notifications
* SQLite Database Integration
* Historical Device Tracking
* Streamlit Dashboard
* Docker Deployment
* Automated Reporting

---

## Learning Outcomes

Through this project, the following cybersecurity concepts were implemented and practiced:

* Network Scanning
* ARP Protocol Analysis
* Device Enumeration
* Security Monitoring
* Detection Engineering
* Log Management
* Python Automation
* Linux-Based Security Operations

---

## Author

**Abhishek Kunche**

GitHub: https://github.com/Abhishek098
