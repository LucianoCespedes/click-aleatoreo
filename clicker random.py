import pyautogui as p
import random
import time , keyboard

for i in range(232321313123123120000):
    x=random.randint(100,900)
    y=random.randint(100,900)
    p.moveTo(x,y)
    if keyboard.is_pressed("q"):
        print("Programa detenido por el usuario.")
        break

    p.rightClick()
    p.click(button="right")

    p.moveTo(x+1,y)
    p.click()
    time.sleep(0.0001)

    
