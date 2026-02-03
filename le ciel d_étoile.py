import turtle
from random import *


def etoile():
    taille = randint(20, 50)
    turtle.fillcolor(randrange(256), randrange(256), randrange(256))
    turtle.left(randrange(360))
    turtle.begin_fill()
    for i in range(5):
        turtle.forward(taille)
        turtle.right(144)

    turtle.end_fill()

turtle.Screen().colormode(255)
turtle.Screen().setup(720, 460)
turtle.speed(0)

for i in range(100):
    turtle.penup()
    turtle.goto(randint(-320, 320), randint(-200, 200))
    turtle.pendown()
    etoile()

turtle.done()