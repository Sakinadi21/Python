import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
screen = turtle.Screen()
screen.bgcolor("black")

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple"]
t.penup()
t.goto(0, -20)
t.pendown()

for i in range(250):
    t.pencolor(colors[i % 7])
    t.pensize(i / 25 + 1)
    t.forward(i)
    t.left(59)

# ✍️ Write NSTU IIT in center
t.penup()
t.goto(0, 10)
t.color("white")
t.write(
    "SAKIBA_18",
    align="center",
    font=("Kalpurush", 36, "bold")
)

turtle.done()
