import turtle
from random import choice, randint, randrange


def generateur_de_la_neige():
    turtle.pendown()
    taille = randrange(5, 30, 5)
    turtle.pencolor(choice(couleurs))
    for i in range(8):
        for j in range(3):
            turtle.forward(taille)
            turtle.right(45)
            turtle.forward(taille)
            turtle.backward(taille)
            turtle.left(90)
            turtle.forward(taille)
            turtle.backward(taille)
            turtle.right(45)
        turtle.forward(taille)
        turtle.backward(taille * 4)
        turtle.right(45)

quantite = randint(5, 10)
couleurs = ['blue', 'DarkSlateGray1', 'aquamarine1', 'azure4', 'DarkGoldenrod2', 'DarkOrange3', 'LightSeaGreen', 'gold2']
turtle.Screen().setup(1000, 600)
turtle.showturtle()
turtle.speed(0)
for i in range(quantite):
    turtle.penup()
    turtle.goto(randint(-400, 400), randint(-200, 200))
    generateur_de_la_neige()

