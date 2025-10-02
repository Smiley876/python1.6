#import library
import turtle

#set canvas
turtle.Screen().bgcolor('black')
turtle.Screen().setup(600, 600)
turtle.title('Square')

#set pen
pen = turtle.Turtle()

#set pen properties
turtle.pensize(3)
turtle.color('white')

#draw square
for i in range(4):
    turtle.forward(180)
    turtle.right(90)

#finish
turtle.done()
