import turtle

t = turtle.Turtle()
t.speed(0)              # Fastest speed
t.color("brown")        # Tree trunk color
t.left(90)              # Face upward
t.up()
t.backward(100)         # Move down to start position
t.down()
t.shape("turtle")

def tree(i):
    if i < 10:          # Stop recursion
        return
    else:
        t.forward(i)    # Draw branch

        t.color("orange")
        t.circle(2)     # Leaf / fruit
        t.color("brown")

        t.left(30)      # Left branch
        tree(3 * i / 4)

        t.right(60)     # Right branch
        tree(3 * i / 4)

        t.left(30)      # Reset direction
        t.backward(i)   # Go back to branch start

tree(100)               # Start drawing the tree
t.hideturtle()
turtle.done()
