# Lab Setup

## Objective
Create a safe, beginner-level environment for learning the penetration-testing workflow without targeting other devices.

## Requirements
- Windows 10/11
- VS Code (optional, for editing and running the project)
- Python 3

## Setup
1. Extract the project ZIP.
2. Open the extracted `Penetration-Testing-Simulation` folder in VS Code.
3. Open the integrated terminal.
4. Check Python:
   ```powershell
   python --version
   ```
5. Run the included local-only scanner:
   ```powershell
   python scanning/local_port_check.py
   ```

## Network scope
The script is intentionally restricted to `127.0.0.1` (localhost). Do not modify it to scan public IP addresses or devices you do not own or have explicit permission to assess.

## Evidence
Capture your own screenshots showing:
- The project folder in VS Code.
- The Python version in the terminal.
- The local scanner command and its actual output.
- Your completed findings report.

Do not present sample output or the illustrative report as if it came from a real assessment.
