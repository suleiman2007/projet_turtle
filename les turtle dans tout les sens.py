import turtle


n = int(input())
turtle.showturtle()
turtle.shape('turtle')
turtle.penup()

turtle.stamp(10)
for i in range(n):
    turtle.forward(100)
    turtle.stamp()
    turtle.left(180)
    turtle.forward(100)
    turtle.right(180-360/n)