import turtle

screen = turtle.Screen()
pen = turtle.Turtle()

pen.color("black")

for _ in range(4):
    pen.forward(100)
    pen.left(90)

screen.mainloop()
