# ⚠️ NotNet

**A Python-based Windows experiment**

NotNet is an experimental Python application created to demonstrate Windows startup mechanisms and network-control commands.

> 🚨 **WARNING — POTENTIALLY DISRUPTIVE SOFTWARE**
>
> This program modifies the Windows Startup folder and repeatedly issues commands that disconnect the computer from Wi-Fi.
>
> **DO NOT run this program on your primary computer or any system containing important data.**
>
> Use only in an isolated, disposable testing environment with explicit authorization.

[Download](https://github.com/ariakr1394/NotNet/releases/tag/main)

---

## 📌 Features

NotNet demonstrates the following behaviors:

- **Startup Persistence:** Copies its executable into the current user's Windows Startup folder.
- **Wi-Fi Disconnection:** Repeatedly requests Windows to disconnect from the current wireless network.
- **Executable Detection:** Detects whether it is running as a Python script or a frozen executable.
- **Background Execution:** Suppresses command-window output.

## 🛠️ Technologies

- Python
- os
- sys
- time
- shutil
- subprocess

## 🔬 Project Purpose

NotNet was created strictly as an educational experiment to explore:

- Windows startup behavior.
- Python executable packaging.
- Operating system command execution.
- Basic Windows persistence concepts.
- Security awareness and malware-like behavior analysis.

This project is not intended to be used as a real-world application.

## ⚠️ Security Notice

NotNet exhibits behaviors commonly associated with potentially unwanted or malicious software.

In particular:

- It creates a startup entry by copying itself.
- It repeatedly attempts to interrupt Wi-Fi connectivity.
- It does not provide a normal user-facing configuration interface.

Do not execute it on computers belonging to other people, organizations, schools, or public infrastructure.

## 🧹 Cleanup

If you have executed NotNet and want to remove it:

1. Open **Windows Task Manager** (`Ctrl + Shift + Esc`).
2. Find the running `NotNet.exe` process and terminate it.
3. Press `Win + R`, type `shell:startup`, and press Enter.
4. Locate `NotNet.exe` in the Startup folder and delete it.
5. Restart Windows and verify that normal network connectivity has been restored.

**Important:** If your executable has a different filename, use that filename instead of `virus.exe`.

## ▶️ Execution Behavior

NotNet does not run merely because it exists on your computer.

It must first be executed. However, after its first execution, it copies itself into the Windows Startup folder, allowing Windows to launch it automatically during subsequent user logins.

## 📜 Disclaimer

This project is provided for educational and research purposes only.

The author does not encourage unauthorized execution, disruption of network services, or deployment on systems without the owner's permission.

**You are responsible for how you use this software.**
