import turtle
import math
t = turtle.Turtle()
t.color("red","yellow")
t.speed(0)
t.begin_fill()
for i in range(2000):
    t.forward(math.sqrt(i))
    t.left(i%190)
t.end_fill()


turtle.done()