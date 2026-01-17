import pyautogui
import pyperclip
import time

content = ""

with open(
    "text_1.txt",
    "r",
    encoding="utf-8",
) as f:
    content = f.read()
    pyperclip.copy(content)

time.sleep(8)

pyperclip.copy(content)

for i in range(100):
    pyautogui.hotkey("ctrl", "v")
    pyautogui.hotkey("enter")
    time.sleep(1)
