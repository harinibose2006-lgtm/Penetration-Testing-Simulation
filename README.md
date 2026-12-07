# Penetration Testing Simulation

A beginner-friendly, **local-only** cybersecurity lab project for learning the phases of a basic penetration test.

## Scope and safety
- The included scanner only accepts `127.0.0.1` (your own computer).
- It checks a small, configurable list of TCP ports using Python's standard library.
- It does not exploit services, attempt logins, change settings, or scan other devices.
- Findings in `reports/sample_report.md` are clearly marked as **illustrative sample data**, not real scan results.

## Project structure
```text
Penetration-Testing-Simulation/
├── scanning/
│   └── local_port_check.py
├── reports/
│   ├── sample_report.md
│   └── report_template.md
├── screenshots/
│   └── README.md
├── LAB_SETUP.md
└── README.md
```

## Run the local check
1. Install Python 3 on Windows if it is not already installed.
2. Open this folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:
   ```powershell
   python scanning/local_port_check.py
   ```
5. Save the terminal output as your own evidence. Only results produced on your computer should be reported as actual findings.

## Suggested workflow
1. Set the scope to your own machine.
2. Run the local port check.
3. Review any open ports and identify the software that owns them.
4. Research the software/version using vendor documentation and trusted vulnerability advisories.
5. Record evidence, impact, and remediation in `reports/report_template.md`.

## Limitations
This is a safe educational simulation, not a full professional penetration test. It does not perform service fingerprinting, vulnerability exploitation, or authenticated testing.
