# import turtle
# t=turtle.Turtle()
# list1 = ["yellow","blue","red","purple","orange"]
# t.up()
# t.goto(200,0)
# # for i in range(5):
# #     t.down()
# #     t.fillcolor(list1[i])
# #     t.begin_fill()
# #     t.circle(50)
# #     t.end_fill()
# #     t.up()
# #     t.bk(100)

# for i in range (4):
#     t.down()
#     t.fillcolor(list1[i])
#     t.pensize(20)
#     t.circle(100)
#     t.up()
#     t.bk(150)
# turtle.done()


import turtle

t = turtle.Turtle()
t.speed(5)

colors = ["yellow", "blue", "red", "purple", "orange"]

t.penup()
t.goto(200, 0)

for i in range(4):
    t.pendown()
    t.pensize(20)
    t.pencolor(colors[i])
    t.circle(100)
    t.penup()
    t.setx(t.xcor() - 220)   # move left properly

turtle.done()
