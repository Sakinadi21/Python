import turtle
import math
import time

screen = turtle.Screen()
screen.bgcolor("skyblue")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Draw flag pole
def pole():
    t.up()
    t.goto(-250, -200)
    t.down()
    t.pensize(8)
    t.color("brown")
    t.goto(-250, 200)

# Draw waving flag
def draw_flag(offset):
    t.clear()
    pole()

    width = 400
    height = 240

    # Green waving flag
    t.color("green")
    t.begin_fill()
    for x in range(width):
        y = math.sin((x + offset) * 0.05) * 10
        t.goto(-250 + x, 120 + y)
    for x in range(width, -1, -1):
        y = math.sin((x + offset) * 0.05) * 10
        t.goto(-250 + x, -120 + y)
    t.end_fill()

    # Red circle (sun)
    t.up()
    t.goto(-80, -40 + math.sin(offset * 0.05) * 10)
    t.down()
    t.color("red")
    t.begin_fill()
    t.circle(80)
    t.end_fill()

# Animation loop
offset = 0
while True:
    draw_flag(offset)
    offset += 2
    time.sleep(0.03)
turtle.done()