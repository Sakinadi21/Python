import turtle

t = turtle.Turtle()
t.speed(0)
colors = ["blue","cyan","purple","pink"]

for i in range(250):
    t.pencolor(colors[i % 4])
    t.circle(i / 3, 60)
    t.left(20)

turtle.done()
