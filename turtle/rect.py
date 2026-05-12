import turtle

t = turtle.Turtle()
t.color("blue")
wn= turtle.Screen()
wn.bgcolor("lightyellow")
t.fillcolor("red")
for i in range (4):
    t.forward(100)
    t.left(90)
t.end_fill()
# Keep window open until manually closed
turtle.done()
