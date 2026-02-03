import turtle


turtle.showturtle()
turtle.hideturtle()
turtle.fillcolor('black')
for i in range(2):
    turtle.begin_fill()
    turtle.goto(50, 0)
    turtle.goto(50, 160)
    turtle.goto(0, 160)
    turtle.goto(0, 0)
    turtle.end_fill()

for j in ['green', 'yellow', 'red']:
    turtle.penup()
    turtle.goto(25, 10 + 50 * ['green', 'yellow', 'red'].index(j))
    turtle.pendown()
    turtle.fillcolor(j)
    turtle.begin_fill()
    turtle.circle(20)
    turtle.end_fill()

