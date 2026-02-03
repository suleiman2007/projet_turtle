import turtle as t


t.showturtle()
taille = 1
colors = ['red', 'blue', 'yellow', 'green', 'violet', 'orange']
for i in range(1,49):
    t.pencolor(colors[i % 6])
    t.pensize(taille)
    t.forward(5 * i)
    t.left(45)
    taille += i % 2 == 0