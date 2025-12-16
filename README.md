# 🚫 Focus Mode: Website Blocker (Day 11)

A Python script that temporarily blocks access to distracting websites by modifying the operating system's `hosts` file. It redirects specified URLs to `localhost` (127.0.0.1) during working hours.

**Part of the "15 Days, 15 Projects" Challenge.**

## 🚀 Features

* **Time-Based Blocking:** Automatically activates during set hours (e.g., 08:00 - 16:00).
* **Unblocking:** Automatically restores access when work hours are over.
* **Custom List:** Easy to add or remove sites (Facebook, Reddit, Twitter, etc.).

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Module:** `datetime` (Time logic).
* **System Access:** File I/O (Requires Admin Privileges).

## ⚠️ Critical Requirement

**You MUST run this script as ADMINISTRATOR (Windows) or SUDO (Mac/Linux).**
The script modifies a protected system file. It will fail with `PermissionError` if run normally.

## ⚙️ Configuration

### 1. Paths (Auto-detected in script, but good to know)
* **Windows:** `C:\Windows\System32\drivers\etc\hosts`
* **Mac/Linux:** `/etc/hosts`

### 2. Settings (in `main.py`)
```python
SITES_TO_BLOCK = ["[www.facebook.com](https://www.facebook.com)", "facebook.com", "[www.youtube.com](https://www.youtube.com)"]
WORK_START = 9  # 9 AM
WORK_END = 17   # 5 PM

# Windows
python main.py

# Mac/Linux
sudo python3 main.py