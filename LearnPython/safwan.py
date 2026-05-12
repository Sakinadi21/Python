import turtle

# Setup
t = turtle.Turtle()
t.speed(5)
t.pensize(3)

# Move to starting position
t.penup()
t.goto(-200, 0)
t.pendown()

# Draw S
t.forward(40)
t.backward(40)
t.right(90)
t.forward(25)
t.left(90)
t.forward(40)
t.right(90)
t.forward(25)
t.left(90)
t.backward(40)

# Move to next letter: A
t.penup()
t.goto(-120, 0)
t.pendown()
t.left(75)
t.forward(50)
t.right(150)
t.forward(50)
t.backward(25)
t.right(105)
t.forward(15)

# Move to next letter: F
t.penup()
t.goto(-60, 0)
t.pendown()
t.right(105)
t.forward(50)
t.backward(50)
t.right(90)
t.forward(40)
t.backward(40)
t.right(90)
t.forward(25)
t.left(100)
t.forward(40)

# Move to next letter: W
t.penup()
t.goto(10, 0)
t.pendown()
t.left(90)
t.right(15)
t.forward(50)
t.right(135)
t.forward(25)
t.left(90)
t.forward(25)
t.right(135)
t.forward(50)

# Move to next letter: A
t.penup()
t.goto(80, 0)
t.pendown()
t.left(75)
t.forward(50)
t.right(150)
t.forward(50)
t.backward(25)
t.right(105)
t.forward(15)

# Move to next letter: N
t.penup()
t.goto(140, 0)
t.pendown()
t.left(105)
t.forward(50)
t.right(150)
t.forward(50)
t.left(150)
t.forward(50)

turtle.done()
