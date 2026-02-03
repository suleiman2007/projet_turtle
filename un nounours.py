import turtle


turtle.showturtle()
for i in range(2):
    turtle.circle(120, 120)
    turtle.circle(-30)

turtle.circle(120, 120)
turtle.circle(60)
turtle.penup()
turtle.goto(0, 20)
turtle.pendown()
turtle.goto(0, 60)
turtle.circle(20)
turtle.penup()
turtle.goto(45, 130)
turtle.dot(20)
turtle.goto(-45, 130)
turtle.dot(20)

