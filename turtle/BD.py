import turtle            # Import the turtle graphics module

t = turtle.Turtle()      # Create a turtle object named t
t.speed(3)               # Set drawing speed (1=slow, 10=fast)

# Function to draw a green rectangle (flag background)
def rectangle(color):
    t.begin_fill()           # Start filling the shape
    t.fillcolor(color)       # Set fill color (green)
    
    for i in range(2):       # Loop runs twice (for rectangle)
        t.forward(400)       # Draw the length of the flag
        t.right(90)          # Turn right 90 degrees
        t.forward(240)       # Draw the width of the flag
        t.right(90)          # Turn right 90 degrees again
        
    t.end_fill()             # Stop filling the shape

# Function to draw a red circle (sun)
def circle(color):
    t.begin_fill()           # Start filling the circle
    t.fillcolor(color)       # Set fill color (red)
    t.circle(80)             # Draw a circle with radius 80
    t.end_fill()             # Stop filling the circle

# Move turtle to starting position for the green rectangle
t.up()                       # Lift pen (no drawing)
t.goto(-200, 120)            # Move turtle to top-left position
t.down()                     # Put pen down (start drawing)

rectangle("green")           # Call rectangle function to draw green flag

# Move turtle to position for the red circle
t.up()                       # Lift pen
t.goto(30, -60)              # Move slightly left of center
t.down()                     # Put pen down

circle("red")                # Call circle function to draw red sun

t.hideturtle()               # Hide the turtle arrow
turtle.done()                # Keep the window open until closed
