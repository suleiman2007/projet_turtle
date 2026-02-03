import turtle as t

t.Screen().bgcolor("lightgreen")
t.showturtle()
t.shape("turtle")
t.penup()
for i in range(38):
  t.forward(2 * i)
  t.stamp()
  t.right(22.5)