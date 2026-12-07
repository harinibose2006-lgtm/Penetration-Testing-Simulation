# PENETRATION TESTING SIMULATION

## 1. Introduction
This project demonstrates a basic penetration testing simulation using Python and Windows networking tools.

## 2. Objective
To identify open ports, running processes and potential network security risks on the local computer.

## 3. Tools Used
- Visual Studio Code
- Python 3.12.1
- Windows Command Prompt
- Netstat
- Tasklist

## 4. Network Scanning Results

Target: 127.0.0.1

Total open ports identified: 2

| Port | Status |
|---|---|
| 445 | Open |
| 3306 | Open |

## 5. Process Identification

- Port 445 – System process (PID 4)
- Port 3306 – mysqld.exe (PID 6932)
- Port 33060 – mysqld.exe (PID 6932)

## 6. Potential Security Risks

- SMB service exposure through port 445.
- MySQL service listening through port 3306.
- MySQL X Protocol listening through port 33060.

These observations require further security verification.

## 7. Recommendations

- Restrict unnecessary network access.
- Configure Windows Firewall.
- Use strong database authentication.
- Keep software updated.
- Disable unused services.

## 8. Conclusion

The project successfully demonstrated local port scanning and process identification. Two open ports were identified, and their associated processes were examined.

This exercise helped understand basic network scanning and security assessment concepts.