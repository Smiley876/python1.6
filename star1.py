import turtle

# function
def draw_triangle(pen, length):
    for _ in range(3):
        pen.forward(length)
        pen.left(120)

# canvas
screen = turtle.Screen()
screen.bgcolor('white')
screen.setup(600, 600)
screen.title('Star')

# pen
pen = turtle.Turtle()
pen.pensize(3)
pen.color('lightblue')

# draw first triangle (pointing up)
draw_triangle(pen, 100)

# move pen to overlap for inverted triangle
pen.penup()
pen.forward(100)
pen.left(90)
pen.forward(50)
pen.left(90)
pen.pendown()

# second triangle (pointing down)
draw_triangle(pen, 100)

turtle.done()
