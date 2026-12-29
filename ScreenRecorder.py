import cv2 as c
import numpy as np
import pyautogui as p

# create resolution 
rs = p.size()

# file name in which we store the recording 

fn = input("enter any file name and path: ")

# fix the frame rate
fourcc = c.VideoWriter_fourcc(*"mp4v")
output = c.VideoWriter(
    fn,
    fourcc,
    20.00,
    rs
)

#  create recording module 

c.namedWindow("live_recording",c.WINDOW_NORMAL)
c.resizeWindow("live_recording",(600,400))
while True:
    img = p.screenshot()
    f = np.array(img)
    f = c.cvtColor(f,c.COLOR_BGR2RGB)
    output.write(f)
    c.imshow("live_recording",f)
    if c.waitKey(1) == ord('q'):
        break

output.release()
c.destroyAllWindows()    