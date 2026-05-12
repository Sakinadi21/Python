import turtle

t = turtle.Turtle()
t.speed(0)
colors = ["red","blue","purple","orange","green"]

for i in range(72):
    t.pencolor(colors[i % 5])
    t.circle(100)
    t.left(5)

turtle.done()
