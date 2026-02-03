from turtle import *


hideturtle()

circle(20)
goto(0, 20)


q = {"Est":(110, 10), "Sud": (0, -100), "Ouest": (-110, 10), "Nord": (0, 110)}
for k, (x, y) in q.items():
    forward(80)
    penup()
    goto(x, y)
    write(k, align='center')
    goto(0, 20)
    pendown()
    right(90)


done()
