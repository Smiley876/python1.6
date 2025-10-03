import turtle as tur
import colorsys as cs

#turtle
tur.speed(0) #maximam speed for pen
tur.pensize(2)

    #screen
tur.setup(800, 800)
tur.bgcolor('black') 
tur.colormode(1.0)  # allow 0–1 RGB values

#loop
for j in range(25):
    for i in range(15): #15 pedals
        tur.color(cs.hsv_to_rgb(i/15, j/25, 1)) #color changing
        tur.right(90) #turn right
        tur.circle(200 - j*4, 90) #draw circle 
        tur.left(90) #turn left
        tur.circle(200 - j*4, 90) #draw circle
        tur.right(180) #turn right
        tur.circle(50, 24)
tur.hideturtle()

tur.done()
