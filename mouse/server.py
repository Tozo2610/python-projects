from flask import Flask
from flask_cors import CORS
import subprocess
import os
import time

app=Flask(__name__)
CORS(app)

RESTING_X=1080
RESTING_Y=307

SPEED_CONTROL_X=831
SPEED_CONTROL_Y=637

SPEED_1_Y=503
SPEED_1_5_Y=563
SPEED_2_Y=593

TIME_TO_SLEEP_1=0.25
TIME_TO_SLEEP_2=0.5

SPEED_CURRENT=1

def get_mouse_movt_cmd(x,y)->str:
    return f"xdotool mousemove {x} {y}"

def smoothly_move(x2, y2, steps=20, delay=0.01):

    out = subprocess.check_output(
        "xdotool getmouselocation",
        shell=True
    ).decode()

    parts = out.split()

    x1 = int(parts[0].split(":")[1])
    y1 = int(parts[1].split(":")[1])

    for i in range(steps + 1):

        x = int(x1 + (x2 - x1) * i / steps)
        y = int(y1 + (y2 - y1) * i / steps)

        os.system(f"xdotool mousemove {x} {y}")

        time.sleep(delay)

@app.route("/speedup")
def speedup():
    global SPEED_CURRENT

    smoothly_move(SPEED_CONTROL_X,SPEED_CONTROL_Y)
    time.sleep(TIME_TO_SLEEP_2)
    os.system("xdotool click 1")
     
    print(str(SPEED_CURRENT)+" -> ",end="")

    if (SPEED_CURRENT == 1):
        SPEED_CURRENT = 1.5
        os.system(get_mouse_movt_cmd(SPEED_CONTROL_X, SPEED_1_5_Y))

    elif (SPEED_CURRENT == 1.5):
        SPEED_CURRENT = 2
        os.system(get_mouse_movt_cmd(SPEED_CONTROL_X, SPEED_2_Y))

    print(SPEED_CURRENT)

    time.sleep(TIME_TO_SLEEP_1)
    os.system("xdotool click 1")

    os.system(get_mouse_movt_cmd(RESTING_X, RESTING_Y))

    os.system("xdotool click 1")
    time.sleep(TIME_TO_SLEEP_2)
    os.system("xdotool click 1")

    return "ok"

@app.route("/speeddown")
def speeddown():
    global SPEED_CURRENT

    smoothly_move(SPEED_CONTROL_X,SPEED_CONTROL_Y)
    time.sleep(TIME_TO_SLEEP_2)
    os.system("xdotool click 1")

    print(str(SPEED_CURRENT)+" -> ",end="")

    if (SPEED_CURRENT == 2):
        SPEED_CURRENT = 1.5
        os.system(get_mouse_movt_cmd(SPEED_CONTROL_X, SPEED_1_5_Y))

    elif (SPEED_CURRENT == 1.5):
        SPEED_CURRENT = 1
        os.system(get_mouse_movt_cmd(SPEED_CONTROL_X, SPEED_1_Y))

    print(SPEED_CURRENT)

    time.sleep(TIME_TO_SLEEP_1)
    os.system("xdotool click 1")

    os.system(get_mouse_movt_cmd(RESTING_X, RESTING_Y))

    os.system("xdotool click 1")
    time.sleep(TIME_TO_SLEEP_2)
    os.system("xdotool click 1")

    return "ok"

app.run("0.0.0.0",2610)

