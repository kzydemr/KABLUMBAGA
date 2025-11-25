import turtle,random


ekran=turtle.Screen()
ekran.bgcolor("Red")
def cokgen(kenar,renk,kalınlık):


    kalem=turtle.Turtle()
    kalem.pensize(kalınlık)
    kalem.color(renk)
    for i in range(kenar):
        for i in range(kenar):
            kalem.speed(10)
            kalem.forward(50)
            kalem.right(360/kenar)
        kalem.right(360/kenar)




    turtle.done()

cokgen(54,"yellow",9)
