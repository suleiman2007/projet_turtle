import turtle


turtle.showturtle()
turtle.hideturtle()
turtle.fillcolor('green')
turtle.begin_fill()
for i in range(4):
    turtle.forward(100)
    turtle.right(90)

turtle.end_fill()
turtle.penup()
turtle.backward(15)
turtle.pendown()
turtle.fillcolor('brown')
turtle.begin_fill()
for i in range(3):
    turtle.forward(130)
    turtle.left(120)

turtle.end_fill()
