"""Safe local-only TCP port check for beginner cybersecurity practice.

This script is intentionally restricted to 127.0.0.1.
It does not exploit services or send credentials.
"""
import socket
from datetime import datetime

TARGET = "127.0.0.1"
PORTS = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3306, 3389, 5000, 8000, 8080]

def check_port(port: int, timeout: float = 0.4) -> bool:
    """Return True if a TCP connection to localhost:port succeeds."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((TARGET, port)) == 0

def main() -> None:
    print("LOCALHOST TCP PORT CHECK")
    print(f"Target: {TARGET} (this computer only)")
    print(f"Started: {datetime.now().astimezone().isoformat(timespec='seconds')}")
    print("-" * 48)

    open_ports = []
    for port in PORTS:
        if check_port(port):
            open_ports.append(port)
            print(f"TCP {port:5} : OPEN")
        else:
            print(f"TCP {port:5} : closed or not responding")

    print("-" * 48)
    print(f"Finished. Open ports found: {len(open_ports)}")
    if open_ports:
        print("Open ports:", ", ".join(map(str, open_ports)))
        print("Identify the owning application before drawing security conclusions.")
    else:
        print("No tested ports accepted a connection.")
    print("Note: this is a limited port check, not a vulnerability assessment.")

if __name__ == "__main__":
    main()
