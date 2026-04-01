import pyautogui, platform

pyautogui.FAILSAFE = True   # move mouse to a corner to abort

def scroll_down():
    pyautogui.press('down')      # one post; or .scroll(-500) for pixels :contentReference[oaicite:1]{index=1}

def exit_instagram():
    if platform.system() == "Darwin":          # macOS
        pyautogui.hotkey('command', 'q')
    else:                                      # Windows / Linux
        pyautogui.hotkey('alt', 'f4')
