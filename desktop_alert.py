import time
from plyer import notification

if __name__ == "__main__":
    while True:
        notification.notify(
            title="Take a Break!",
            message="It's time to take a short break and stretch your legs.",
            app_icon=None,  # e.g. 'C:\\icon.ico' on Windows
            timeout=10  # Duration in seconds
        )
        time.sleep(1500)  # Wait for 25 min before sending the next notification