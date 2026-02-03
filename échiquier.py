from turtle import *


hideturtle()
penup()

for g in range(5):
    goto(0, g * 20)
    for i in range(5):
        if (g + i) % 2 == 0:
            fillcolor('black')
        else:
            fillcolor('white')
        
        begin_fill()
        for j in range(4):
            forward(20)
            left(90)
        end_fill()
        forward(20)

goto(0, 0)
pendown()
for i in range(4):
    forward(100)
    left(90)

