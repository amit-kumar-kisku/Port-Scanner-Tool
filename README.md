# Port Scanner Tool

A simple, fast, multi-threaded TCP port scanner written in Python.

Port Scanner scans common ports on a target host and shows which ports are open, along with the service name and banner (if available).

> Use only on your own system / network, or on a system where you have explicit permission.

---

## Features

- Fast multi-threaded scanning
- Common ports, full range (1-65535), or custom range support
- Service name detection for well-known ports
- Basic banner grabbing for open ports
- Clean summary output with scan time

---

## Requirements

- Python 3.8+
- No external libraries required (uses only `socket`, `threading`, `datetime`)

---

## Installation

```bash
git clone https://github.com/amit-kumar-kisku/Port-Scanner-Tool.git
cd Port-Scanner-Tool
```

---

## Usage

```bash
python port_scanner_tool.py
```

You will be asked for:

1. **Target** - IP or hostname (press Enter for `localhost`)
2. **Port Range Option:**
   - `1` - Common ports only (fast)
   - `2` - All ports 1-65535 (slow)
   - `3` - Custom range (e.g. `1-1000`)

### Example

```
Network Scanner - Enter your target

  Target (IP/hostname) [default: localhost]: localhost

  Port Range Options:
  1. Common ports only (fast)
  2. All ports 1-65535 (slow)
  3. Custom range (e.g., 1-1000)

  Your choice [1/2/3, default: 1]: 1
```

### Example Output

```
============================================================
       Python Network Port Scanner
       Use only for your own system/network!
============================================================

  Target  : localhost
  IP      : 127.0.0.1
  Hostname: localhost
  Time    : 2026-11-29 10:00:00
------------------------------------------------------------
  Scanning ports...

  [OPEN]  Port    80  ->  HTTP
  [OPEN]  Port   443  ->  HTTPS

============================================================
  Scan Complete!
  Open Ports: 2
  Total Checked: 18
  Time Taken: 1 seconds
============================================================
```

---

## How It Works

1. `get_host_info()` resolves the target hostname to an IP address.
2. `scan_port()` tries a TCP connection using `socket.connect_ex()`.
   - Return value `0` means the port is open.
3. For open ports, it tries to grab a banner by sending a simple HTTP request.
4. `scan_host()` runs scans in parallel using threads (default: 100 threads) for speed.
5. At the end, it prints a sorted summary of all open ports.

---

## Project Structure

```
port_scanner/
├── port_scanner_tool.py
└── README.md
```

---

## Scanned Ports

| Port | Service | Port | Service |
|------|---------|------|---------|
| 21 | FTP | 443 | HTTPS |
| 22 | SSH | 445 | SMB |
| 23 | Telnet | 3306 | MySQL |
| 25 | SMTP | 3389 | RDP |
| 53 | DNS | 5432 | PostgreSQL |
| 80 | HTTP | 6379 | Redis |
| 110 | POP3 | 8080 | HTTP-Alt |
| 143 | IMAP | 8443 | HTTPS-Alt |
| 27017 | MongoDB | 5900 | VNC |

---

## Disclaimer

This tool is for **educational purposes only**.

Do not scan networks or systems you do not own or do not have permission to test. Unauthorized scanning may be illegal and may get your IP blocked.

---

## License

MIT License - free to use, modify and share.
