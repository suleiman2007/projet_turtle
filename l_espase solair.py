from turtle import *
from math import *


Screen().setup(800, 800)
showturtle()
speed(0)
showturtle()
les_planetes = {'Soleil': (150, 'yellow'), 
                'Mercure': (30, 'goldenrod3'), 
                'Vénus': (30, 'orange2'),
                'Terre': (30, 'PaleGreen2'),
                'Mars': (30, 'OrangeRed'),
                'Jupiter': (50, 'goldenrod4'),
                'Saturne': (40, 'gold1'),
                'Uranus': (30, 'DeepSkyBlue2'),
                'Neptune': (30, 'blue'),
                'Pluton': (5, 'DarkOrange')}
penup()
goto(-590, 0)
pendown()

for n, (t, c) in les_planetes.items():
    penup()
    goto(xcor() + t, t * -1 - 20)
    write(n, align='center')
    goto(xcor(), -(t) + 20)
    pendown()
    fillcolor(c)
    begin_fill()
    circle(t)
    end_fill()
    if n == 'Saturne':
        penup()
        goto(xcor(), 0)
        goto(xcor(), 0 - (t // 4))
        pendown()
        a = t + 10
        b = t - 10
        dx = xcor()
        dy = ycor()
        for deg in range(361):
            rad = radians(deg)
            x = a * sin(rad) + dx
            y = -b * cos(rad) + b + dy
            goto(x, y)
    penup()
    goto(xcor() + t + 20, 0)

done()
