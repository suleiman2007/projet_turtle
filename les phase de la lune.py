import turtle

turtle.Screen().setup(640, 480)
turtle.showturtle()
turtle.penup()
turtle.shape('circle')
turtle.shapesize(10)
turtle.color('black')
turtle.Screen().bgcolor('black')
turtle.dot(200, 'white')
turtle.speed(0)
turtle.goto(200, 0)

for _ in range(400):
    turtle.backward(1)

