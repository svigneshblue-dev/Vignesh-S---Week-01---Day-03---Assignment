import pyautogui
import time
from datetime import datetime

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

time.sleep(2)
pyautogui.hotkey('win','r')
pyautogui.typewrite('chrome')
pyautogui.press('enter')

time.sleep(2)
pyautogui.hotkey('ctrl','t')
pyautogui.typewrite('https://news.google.com/home?hl=en-US&gl=US&ceid=US:en',interval=0.03)
pyautogui.press('enter')
time.sleep(3)

pyautogui.moveTo(250, 500, duration=0.5)
pyautogui.dragTo(1000, 500, duration=0.5, button="left")
pyautogui.hotkey('ctrl','c')

time.sleep(2)
pyautogui.hotkey('win','r')
pyautogui.typewrite('excel')
pyautogui.press('enter')

time.sleep(8)
pyautogui.hotkey('ctrl','n')
time.sleep(2)
pyautogui.click(300,200)

time.sleep(2)
pyautogui.typewrite('Date')
pyautogui.press('tab')
current_date = datetime.now().strftime("%d-%m-%Y")
pyautogui.typewrite(current_date)
time.sleep(1)
pyautogui.press('tab')
pyautogui.typewrite('Time')
current_time = datetime.now().strftime("%I:%M:%S %p")
pyautogui.press('tab')
pyautogui.typewrite(current_time)
time.sleep(1)
pyautogui.press('tab')
pyautogui.typewrite('News')
time.sleep(1)
pyautogui.press('tab')
pyautogui.hotkey('ctrl','v')
time.sleep(1)
pyautogui.press('tab')
pyautogui.typewrite('have a good day')


time.sleep(2)
pyautogui.hotkey('ctrl','s')
time.sleep(2)
filename = f"daily_report_{current_date}"
pyautogui.typewrite(filename)
pyautogui.press('tab')
pyautogui.press('tab')
pyautogui.press('down')
pyautogui.press('enter')
pyautogui.press('down')
pyautogui.press('tab')
pyautogui.press('tab')
pyautogui.press('enter')
time.sleep(5)

screenshot = pyautogui.screenshot()
screenshot.save("assignment1.png")
