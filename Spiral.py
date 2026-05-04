import turtle
my_wn = turtle.Screen()
my_wn.bgcolor("lightblue")
my_wn.title("Spiral")

my_pen = turtle.Turtle()
size = 0

while True:
    my_pen.fd(size + 1)
    my_pen.left(90)
    size = size - 2
    size = size + 1

turtle.done()