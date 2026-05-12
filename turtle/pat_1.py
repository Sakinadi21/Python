import turtle
t=turtle.Turtle()
t.up()
def draw_filled_circle(x, y, radius, color):
    t.up()
    t.goto(x, y - radius)
    t.down()
    t.begin_fill()
    t.fillcolor(color)
    t.circle(radius)
    t.end_fill()
    t.up()
    t.home()

draw_filled_circle(0, 0, 50, "red")
draw_filled_circle(100, 100, 50, "orange")
draw_filled_circle(-100, 100, 50, "blue")
draw_filled_circle(-100, -100, 50, "purple")    
draw_filled_circle(100, -100, 50, "pink")
# t.goto(0,-50)
# t.down()
# t.begin_fill()
# t.fillcolor("red")
# t.circle(50)
# t.end_fill()
# t.up()
# t.home()



# t.goto(100,100)
# t.down()
# t.begin_fill()
# t.fillcolor("orange")
# t.circle(50)
# t.end_fill()
# t.up()
# t.home()




# t.goto(-100,100)
# t.down()
# t.begin_fill()
# t.fillcolor("blue")
# t.circle(50)
# t.end_fill()
# t.up()
# t.home()


# t.goto(-100,-100)
# t.down()
# t.begin_fill()
# t.fillcolor("purple")
# t.circle(-50)
# t.end_fill()
# t.up()
# t.home()



# t.goto(100,-100)
# t.down()
# t.begin_fill()
# t.fillcolor("pink")
# t.circle(-50)
# t.end_fill()
# t.up()
# t.home()