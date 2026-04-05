import pyautogui
import time

TARGETS = [
    "assets/Capture.PNG",
    "assets/Slow.PNG"
]

CONFIDENCE = 0.8
SCAN_DELAY = 0.5

CLICK_COOLDOWN = 6  # 5 detik

last_clicked = {target: 0 for target in TARGETS}

print("Starting auto clicker... (CTRL+C untuk stop)")
time.sleep(7)

try:
    while True:
        now = time.time()
        found = False

        for target in TARGETS:
            try:
                location = pyautogui.locateOnScreen(target, confidence=CONFIDENCE)
            except:
                location = None

            if location and (now - last_clicked[target] >= CLICK_COOLDOWN):
                x, y = pyautogui.center(location)
                pyautogui.click(x, y)

                last_clicked[target] = now
                print(f"Clicked {target} at ({x}, {y})")

                found = True
                break

        if not found:
            print("No target ready...")

        time.sleep(SCAN_DELAY)

except KeyboardInterrupt:
    print("\nStopped.")