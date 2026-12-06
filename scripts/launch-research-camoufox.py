"""Launch interactive Camoufox browser on display :98 with residential proxy."""
import os
import signal
import sys
import time

from camoufox.sync_api import Camoufox

PROXY_HOST = os.environ.get("PROXY_HOST", "gw.dataimpulse.com")
PROXY_PORT = os.environ.get("PROXY_PORT", "823")
PROXY_USER = os.environ.get("PROXY_USER", "")
PROXY_PASS = os.environ.get("PROXY_PASS", "")
PROXY_COUNTRY = os.environ.get("PROXY_COUNTRY", "us")
PROFILE_DIR = os.environ.get("PROFILE_DIR", "/profiles/research-twitter")
START_URL = os.environ.get("START_URL", "https://x.com")

# Build proxy username with country targeting and sticky session
proxy_username = f"{PROXY_USER}__cr.{PROXY_COUNTRY}"

proxy_config = {
    "server": f"http://{PROXY_HOST}:{PROXY_PORT}",
    "username": proxy_username,
    "password": PROXY_PASS,
}

print(f"Launching Camoufox...")
print(f"  Proxy: {PROXY_HOST}:{PROXY_PORT} (country: {PROXY_COUNTRY})")
print(f"  Profile: {PROFILE_DIR}")
print(f"  URL: {START_URL}")
print(f"  Display: {os.environ.get('DISPLAY', ':98')}")

os.makedirs(PROFILE_DIR, exist_ok=True)

running = True

def handle_signal(sig, frame):
    global running
    print(f"\nReceived signal {sig}, shutting down...")
    running = False

signal.signal(signal.SIGTERM, handle_signal)
signal.signal(signal.SIGINT, handle_signal)

with Camoufox(
    headless=False,
    persistent_context=True,
    user_data_dir=PROFILE_DIR,
    proxy=proxy_config,
    geoip=True,
    humanize=True,
    block_webrtc=True,
    locale="en-US",
    os=["windows"],
    window=(1280, 900),
) as browser:
    # Open a single page — user can navigate freely via VNC
    page = browser.pages[0] if browser.pages else browser.new_page()
    page.goto("https://browserleaks.com/ip", wait_until="domcontentloaded", timeout=60000)
    print(f"  Opened: browserleaks.com/ip")
    print(f"Browser ready. Use VNC to interact — click address bar to navigate.")

    # Keep alive until signaled
    while running:
        try:
            time.sleep(1)
        except KeyboardInterrupt:
            break

    print("Closing browser...")
