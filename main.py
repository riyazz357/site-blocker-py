import time
from datetime import datetime as dt
import platform

# --- CONFIGURATION ---
# Sites you want to block (Add more here)
SITES_TO_BLOCK = [
    "www.facebook.com", "facebook.com",
    "www.instagram.com", "instagram.com",
    "www.youtube.com", "youtube.com"
]

# Work Hours (24-hour format)
WORK_START = 9   # 9:00 AM
WORK_END = 17    # 5:00 PM

# Localhost IP (Where we redirect the traffic so it fails)
REDIRECT_IP = "127.0.0.1"

# Automatically detect OS to find the correct hosts file path
if platform.system() == "Windows":
    HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
else:
    # MacOS or Linux
    HOSTS_PATH = "/etc/hosts"

def is_working_hours():
    """Checks if current time is within the work schedule."""
    current_hour = dt.now().hour
    return WORK_START <= current_hour < WORK_END

def manage_blocking():
    """Main logic to block or unblock sites."""
    current_time = dt.now()
    
    # 1. READ current hosts file
    try:
        with open(HOSTS_PATH, 'r+') as file:
            content = file.read()
            
            # --- BLOCKING MODE ---
            if is_working_hours():
                print(f"🔒 FOCUS MODE ON ({current_time.strftime('%H:%M:%S')}) - Blocking sites...")
                
                for site in SITES_TO_BLOCK:
                    if site in content:
                        pass # Already blocked
                    else:
                        # Write the redirection line
                        file.write(f"{REDIRECT_IP} {site}\n")
                        print(f"   -> Blocked: {site}")
            
            # --- UNBLOCKING MODE ---
            else:
                print(f"🔓 FREE TIME ({current_time.strftime('%H:%M:%S')}) - Unblocking sites...")
                
                # We need to rewrite the file WITHOUT the blocked lines
                file.seek(0) # Go to start of file
                lines = file.readlines()
                
                # Filter out lines that contain our blocked sites
                new_lines = []
                for line in lines:
                    if not any(site in line for site in SITES_TO_BLOCK):
                        new_lines.append(line)
                
                # Wipe file and rewrite clean version
                file.seek(0)
                file.truncate()
                file.writelines(new_lines)
                
    except PermissionError:
        print("❌ CRITICAL ERROR: Access Denied.")
        print("   You must run this script as ADMINISTRATOR or SUDO.")
        exit()

# --- MAIN LOOP ---
if __name__ == "__main__":
    print(f"--- 🚫 Focus Mode Started ---")
    print(f"Targeting: {HOSTS_PATH}")
    print(f"Blocking between: {WORK_START}:00 and {WORK_END}:00")
    
    while True:
        manage_blocking()
        # Check again every 60 seconds
        time.sleep(60)