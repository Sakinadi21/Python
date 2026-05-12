import turtle

t = turtle.Turtle()
t.speed(0)
colors = ["yellow","red","purple","blue","green"]

for i in range(200):
    t.pencolor(colors[i % 5])
    t.forward(i)
    t.left(144)

turtle.done()
