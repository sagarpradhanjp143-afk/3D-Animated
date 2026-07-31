import turtle

screen = turtle.Screen()
screen.title("Python Logo Animation")
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(3)
t.pensize(3)
t.hideturtle()

# Draw blue part
t.penup()
t.goto(0, -100)
t.pendown()
t.color("#3776AB", "#3776AB")

t.begin_fill()
t.circle(100, 180)
t.circle(50, 180)
t.circle(-50, 180)
t.circle(-100, 180)
t.end_fill()

# Draw yellow part
t.penup()
t.goto(0, 100)
t.setheading(180)
t.pendown()
t.color("#FFD43B", "#FFD43B")

t.begin_fill()
t.circle(100, 180)
t.circle(50, 180)
t.circle(-50, 180)
t.circle(-100, 180)
t.end_fill()

# Blue eye
t.penup()
t.goto(-25, 40)
t.dot(18, "white")

# Yellow eye
t.goto(25, -40)
t.dot(18, "white")

turtle.done()