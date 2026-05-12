import turtle
import math


screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("#0b0f1a")
screen.title(" Rotating Ring")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)


def draw_text():
    pen.penup()
    pen.goto(0, 20)
    pen.color("#00f5ff")
    pen.write("IIT Girls' Programming Wing",
              align="center",
              font=("Arial", 16, "bold"))

    pen.goto(0, -20)
    pen.color("#a5b4fc")
    pen.write("Code • Create • Empower",
              align="center",
              font=("Kalpurush", 11, "normal"))


angle = 0

def draw_ring():
    global angle
    pen.clear()
    
    draw_text()

    radius = 160
    dots = 60

    for i in range(dots):
        theta = math.radians(i * (360 / dots) + angle)
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)

        pen.penup()
        pen.goto(x, y)

        # glow effect (layered dots)
        pen.dot(8, "#00f5ff")
        pen.dot(4, "#7c3aed")

    angle += 2  # rotation speed

    screen.ontimer(draw_ring, 30)  # smooth animation

# Start animation
draw_ring()

turtle.done()