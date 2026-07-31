import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.width(2)

h = 0

for i in range(250):
    c = colorsys.hsv_to_rgb(h,1,1)
    h += 0.01

    t.color(c)

    for j in range(5):
        t.forward(i)
        t.right(144)

    t.right(5)

turtle.done()