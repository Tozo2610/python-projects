#!/usr/bin/env python3

import time
import subprocess
import sys
import base64
import tempfile
import os

BEEP = """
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qqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq//PkZAAAAAGkAOAAAAAAA0gBwAAATEFNRTMuMTAwqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqTEFNRTMuMTAwqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq
"""

# Detect operating system
PREFIX = os.environ.get("PREFIX", "")

if PREFIX.startswith("/data/data/com.termux/") or "TERMUX_VERSION" in os.environ:
    PLATFORM = "android"
elif sys.platform.startswith("linux"):
    PLATFORM = "linux"
else:
    print("Unsupported operating system.")
    sys.exit(1)


# Validate interval
try:
    INTERVAL = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    if INTERVAL <= 0:
        raise ValueError
except ValueError:
    print("Usage: python3 beep.py [interval_in_seconds]")
    sys.exit(1)


# Decode embedded audio
audio_data = base64.b64decode(BEEP)

with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
    f.write(audio_data)
    SOUND = f.name


# Platform-specific audio functions
def play_sound():
    if PLATFORM == "linux":
        subprocess.Popen(["paplay", SOUND])
    else:
        subprocess.Popen(
            ["termux-media-player", "play", SOUND],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )


def wake_audio():
    return subprocess.Popen([
        "paplay",
        "--raw",
        "--format=s16le",
        "--rate=48000",
        "--channels=2",
        "/dev/zero"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# Initialize platform-specific settings
keepalive = None
WAKEUP_TIME=1
wake_lock_acquired = False

try:
    if PLATFORM == "android":
        subprocess.run(["termux-wake-lock"], check=True)
        wake_lock_acquired = True

    print(f"Repeating timer: every {INTERVAL} seconds")
    print(f"Platform: {PLATFORM}")
    print("Press Ctrl+C to stop.\n")

    next_ring = time.monotonic() + INTERVAL
    rings = 0

    while True:
        remaining = next_ring - time.monotonic()

        # Linux: wake the audio sink
        if PLATFORM == "linux":
            if remaining <= WAKEUP_TIME and keepalive is None:
                keepalive = wake_audio()

        # Time to ring
        if remaining <= 0:
            if keepalive is not None:
                keepalive.terminate()
                keepalive.wait()
                keepalive = None

            rings += 1
            print(f"\rRING! | Rings: {rings}                 ")

            play_sound()

            next_ring += INTERVAL
            continue

        minutes, seconds = divmod(int(remaining + 0.999), 60)

        print(
            f"\rNext ring in: {minutes:02d}:{seconds:02d}"
            f" | Rings: {rings}   ",
            end="",
            flush=True
        )

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\n\nTimer stopped.")

finally:
    if keepalive is not None:
        keepalive.terminate()
        keepalive.wait()

    os.unlink(SOUND)

    if wake_lock_acquired:
        subprocess.run(
            ["termux-wake-unlock"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

