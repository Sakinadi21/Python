import random
import turtle

t = turtle.Turtle()
t.speed(10)

colors = ["red", "green", "blue", "purple", "orange"]

for i in range(36):
    t.color(random.choice(colors))
    t.forward(100)
    t.right(170)  # creates a cool star-like pattern

turtle.done()
