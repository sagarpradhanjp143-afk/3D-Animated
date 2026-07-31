import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.width(2)

h = 0

for i in range(300):
    c = colorsys.hsv_to_rgb(h,1,1)
    h += 0.005

    t.color(c)

    t.forward(i)
    t.left(91)

turtle.done()