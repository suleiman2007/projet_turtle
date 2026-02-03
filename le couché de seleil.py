import turtle


turtle.hideturtle()
turtle.dot(20, 'red')
turtle.pencolor('yellow')
for i in range(-200, 200, 40):
    turtle.goto(i, -200)
    turtle.goto(0,0)
