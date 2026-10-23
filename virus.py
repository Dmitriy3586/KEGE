import pyautogui
import time
import pyperclip



print('У тебя 5 секунд, чтобы открыть нужный чат')
time.sleep(5)

for i in range(50):
    text= f"Спам- сообщение номер {i+1}"
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl","v")
    pyautogui.press("enter")
    time.sleep(0.2)

print("Готово")