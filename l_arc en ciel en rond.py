import turtle


turtle.showturtle()
turtle.hideturtle()
turtle.speed(7)
colors = ("#FF0000", "#FFA600", "#FFFF00", "#62FF00", "#89F590", "#69C5FF", 
  "#1E56FC","#4800FF","#CC00FF","#FF5099")
taille = 100


for i in colors:
    turtle.fillcolor(i)
    turtle.begin_fill()
    turtle.circle(taille)
    turtle.end_fill()
    taille -= 10
    turtle.penup()
    turtle.goto(0, turtle.ycor() + 10)
    turtle.pendown()

