import turtle,random
ekran=turtle.Screen()
ekran.bgcolor("Red")
kalem=turtle.Turtle()

kalem.pensize(9)
kalem.color("white")

for i in range(5):
    kalem.forward(150)
    kalem.right(144)
kalem.left(90)
kalem.forward(30)
kalem.left(14)
kalem.forward(20)
kalem.begin_fill()
kalem.circle(150)
kalem.end_fill()
kalem.color("red")
kalem.begin_fill()
kalem.circle(127)
kalem.end_fill()
turtle.done()