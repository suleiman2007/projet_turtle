import turtle


turtle.speed(7)
turtle.Screen().setup(800, 700)
turtle.showturtle()
turtle.hideturtle()
for i in range(3):
    turtle.goto(300, 0)
    turtle.goto(150, 300)
    turtle.goto(0, 0)

turtle.penup()
turtle.goto(0, 200)
turtle.pendown()
for x, y in [(300, 200), (150, -100), (0, 200)]:
    turtle.goto(x, y)
    turtle.dot(70)

turtle.fillcolor('white')
turtle.pencolor('white')
turtle.begin_fill()
for x, y in [(300, 200), (150, -100), (0, 200)]:
    turtle.goto(x, y)

turtle.end_fill()
