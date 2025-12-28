from pynput.mouse import Button, Controller
import time


mouse = Controller()

intervale= float(input('chose your intervale in ms :'))#for the click in the second

dur = int(input('enter duartion'))

start = time.time()
time.sleep(3)
while time.time() - start < dur :
    mouse.click(Button.left)
    time.sleep(intervale)
print("auto cliker stopped")
