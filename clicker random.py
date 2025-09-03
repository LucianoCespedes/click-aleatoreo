import pyautogui as p
import random

for i in range(10000):

    x=random.randint(100,900)
    y=random.randint(100,900)
    p.moveTo(x,y)

    p.rightClick()
    p.click(button="right")

    p.moveTo(x,y)

    p.click()

    