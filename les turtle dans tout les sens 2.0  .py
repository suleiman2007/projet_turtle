import turtle


turtle.showturtle()
turtle.shape('turtle')
turtle.penup()
turtle.Screen().bgcolor('CadetBlue1')

for i in range(12):
    turtle.forward(80)
    turtle.pendown()
    turtle.forward(10)
    turtle.penup()
    turtle.forward(10)
    turtle.stamp()
    turtle.left(180)
    turtle.forward(100)
    turtle.right(210)