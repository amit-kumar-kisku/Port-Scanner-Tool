#!/usr/bin/env python3
"""
Network Port Scanner - For your own system/network only
Author: Educational Purpose Only
Usage: python3 portpulse.py
"""

import socket
import threading
from datetime import datetime

# Common ports and their services
COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
    443: "HTTPS", 445: "SMB", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 6379: "Redis", 8080: "HTTP-Alt",
    8443: "HTTPS-Alt", 27017: "MongoDB", 5900: "VNC"
}

open_ports = []
lock = threading.Lock()

def scan_port(host, port, timeout=1):
    """Check a single port - whether it is open or not"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()

        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            banner = ""
            # Try to grab banner
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(1)
                s.connect((host, port))
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = s.recv(100).decode(errors="ignore").strip().split("\n")[0]
                s.close()
            except:
                pass

            with lock:
                open_ports.append((port, service, banner))
                print(f"  [OPEN]  Port {port:5d}  ->  {service:15s}  {banner[:50]}")
    except Exception:
        pass

def get_host_info(host):
    """Get basic info of the host"""
    try:
        ip = socket.gethostbyname(host)
        hostname = socket.getfqdn(ip)
        return ip, hostname
    except socket.gaierror:
        return None, None

def print_banner():
    print("=" * 60)
    print("       Python Network Port Scanner")
    print("       Use only for your own system/network!")
    print("=" * 60)

def scan_host(host, port_range="common", threads=100):
    """
    Main scan function
    host: IP or domain (e.g., '192.168.1.1' or 'localhost')
    port_range: 'common', 'all', or custom range like '1-1000'
    """
    print_banner()
    open_ports.clear()

    # Resolve host
    ip, hostname = get_host_info(host)
    if not ip:
        print(f"Host '{host}' could not be resolved. Please check.")
        return

    print(f"\n  Target  : {host}")
    print(f"  IP      : {ip}")
    print(f"  Hostname: {hostname}")
    print(f"  Time    : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 60)
    print("  Scanning ports...\n")

    start_time = datetime.now()

    # Build port list
    if port_range == "common":
        ports = list(COMMON_PORTS.keys())
    elif port_range == "all":
        ports = list(range(1, 65536))
    else:
        try:
            start, end = map(int, port_range.split("-"))
            ports = list(range(start, end + 1))
        except:
            print("Invalid range. Use format: '1-1000'")
            return

    # Scan with threading
    thread_list = []
    for port in ports:
        t = threading.Thread(target=scan_port, args=(ip, port))
        thread_list.append(t)
        t.start()

        # Thread limit
        if len(thread_list) >= threads:
            for t in thread_list:
                t.join()
            thread_list = []

    for t in thread_list:
        t.join()

    # Results
    duration = (datetime.now() - start_time).seconds
    print("\n" + "=" * 60)
    print("  Scan Complete!")
    print(f"  Open Ports: {len(open_ports)}")
    print(f"  Total Checked: {len(ports)}")
    print(f"  Time Taken: {duration} seconds")

    if open_ports:
        print("\n  Summary:")
        print(f"  {'Port':<8} {'Service':<15} {'Banner'}")
        print("  " + "-" * 50)
        for port, service, banner in sorted(open_ports):
            print(f"  {port:<8} {service:<15} {banner[:35]}")

    print("=" * 60)
    return open_ports

# ---------------------------------------------------------
# Main - Change your settings here
# ---------------------------------------------------------

if __name__ == "__main__":
    print("\nNetwork Scanner - Enter your target\n")

    target = input("  Target (IP/hostname) [default: localhost]: ").strip()
    if not target:
        target = "localhost"

    print("\n  Port Range Options:")
    print("  1. Common ports only (fast)")
    print("  2. All ports 1-65535 (slow)")
    print("  3. Custom range (e.g., 1-1000)")
    choice = input("\n  Your choice [1/2/3, default: 1]: ").strip()

    if choice == "2":
        port_range = "all"
    elif choice == "3":
        port_range = input("  Enter range (e.g., 1-1000): ").strip()
    else:
        port_range = "common"

    print()
    results = scan_host(target, port_range)
