import turtle

# Setup
t = turtle.Turtle()
t.speed(5)
t.pensize(5)

# Move to starting position
t.penup()
t.goto(-200, 0)
t.pendown()

# Draw S
t.forward(40)
t.backward(40)
t.right(90)
t.forward(50)
t.left(90)
t.forward(40)
t.right(90)
t.forward(50)
t.left(90)
t.backward(40)

# Move to next letter
t.penup()
t.goto(-120, 0)
t.pendown()

# Draw A
t.left(75)
t.forward(50)
t.right(150)
t.forward(50)
t.backward(25)
t.right(105)
t.forward(15)

# Move to next letter
t.penup()
t.goto(-60, 0)
t.pendown()

# Draw K
t.right(105)
t.forward(50)
t.backward(25)
t.right(45)
t.forward(35)
t.backward(35)
t.right(90)
t.forward(35)

# Move to next letter
t.penup()
t.goto(10, 0)
t.pendown()

# Draw I
t.forward(0)
t.left(90)
t.forward(50)

# Move to next letter
t.penup()
t.goto(50, 0)
t.pendown()

# Draw B
t.forward(50)
t.right(90)
t.circle(-12.5, 180)
t.left(180)
t.circle(-12.5, 180)

# Move to next letter
t.penup()
t.goto(110, 0)
t.pendown()

# Draw A (again)
t.left(90)
t.left(75)
t.forward(50)
t.right(150)
t.forward(50)
t.backward(25)
t.right(105)
t.forward(15)

turtle.done()
