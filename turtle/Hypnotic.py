import turtle

t = turtle.Turtle()
t.speed(0)
colors = ["cyan","magenta","yellow","blue","red","green"]

for i in range(300):
    t.pencolor(colors[i % 6])
    t.forward(i)
    t.left(91)

turtle.done()
