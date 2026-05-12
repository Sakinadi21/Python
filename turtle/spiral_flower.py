import turtle

t = turtle.Turtle()
t.speed(0)
colors = ["red","purple","blue","green","orange","yellow"]

for i in range(250):
    t.pencolor(colors[i % 6])
    t.pensize(i / 12 + 1)
    t.forward(i)
    t.left(58)

turtle.done()
