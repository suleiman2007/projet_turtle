from turtle import *
from random import *


def etoile(x, y):
    goto(x, y)
    taille = randint(20, 50)
    fillcolor(randrange(256), randrange(256), randrange(256))
    left(randrange(360))
    begin_fill()
    for i in range(5):
        forward(taille)
        right(144)

    end_fill()

Screen().colormode(255)
hideturtle()
penup()
speed(0)

Screen().onclick(etoile)
Screen().listen()

done()