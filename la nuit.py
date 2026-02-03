from turtle import *
from random import *
    

def ciel_étoilé():
    speed(0)
    fillcolor('black')
    begin_fill()
    for i in range(4):
        forward(215)
        left(90)
    end_fill()
    fillcolor('yellow')
    for i in range(20):
        goto(randint(0, 210), randint(100, 210))
        taille = randint(10, 15)
        left(randrange(360))
        begin_fill()
        for i in range(5):
            forward(taille)
            right(144)
        end_fill()


def batiments(t):
    penup()
    setheading(0)
    for k, v in t.items():
        goto(30 * k, 0)
        fillcolor('blue')
        begin_fill()
        for _ in range(2):
            forward(30)
            left(90)
            forward(v)
            left(90)
        
        end_fill()
        
    goto(30 * 7, 0)
    begin_fill()
    for i in range(2):
        forward(5)
        left(90)
        forward(v)
        left(90)
    end_fill()


def fenetre(t):
    speed(0)
    penup()
    setheading(0)
    fillcolor('yellow')
    for k, v in t.items():
        places_possible = list(range(0, v, 30))
        for i in range(2):
            places = sample(places_possible, randint(1, len(places_possible)))
            for p in places:
                goto(5 + 15 * i + 30 * k, int(p))
                begin_fill()
                for _ in range(2):
                    forward(10)
                    left(90)
                    forward(25)
                    left(90)
                end_fill()


showturtle()
taille_batiment = {i: randrange(30, 210, 30) for i in range(7)}

ciel_étoilé()
batiments(taille_batiment)
fenetre(taille_batiment)

done()

