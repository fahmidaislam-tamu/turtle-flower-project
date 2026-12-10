
import turtle

screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("lightblue")
screen.title("Colorful Flower")

t = turtle.Turtle()
t.speed(0)

# Flower petals
colors = ["pink", "magenta", "pink",
          "magenta", "pink", "magenta"]

for color in colors:
    t.color(color)
    t.begin_fill()
    t.circle(100, 60)
    t.left(120)
    t.circle(100, 60)
    t.left(120)
    t.end_fill()
    t.left(60)

# Flower center
t.penup()
t.goto(0, -15)
t.pendown()
t.color("red")
t.begin_fill()
t.circle(15)
t.end_fill()

turtle.done()
