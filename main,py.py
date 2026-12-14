import turtle as t
import random
import colorgram

timmy = t.Turtle()

timmy.shape("turtle")
timmy.color("black")
colors = ["dark olive green","medium blue","red","purple","orange red","lawn green"]

  #turtle make square
for i in range(4):  #for square 90 degree
    timmy.forward(100)
    timmy.lt(90)

   #turtle make dotted line
for i in range(10):
    timmy.forward(10)
    timmy.penup()
    timmy.forward(10)
    timmy.pendown()

   #turtle make pentagon
# different shapes
def shape(sides):
    for i in range(sides):     #pentagon angle 72 degree
        angle=360/sides
        timmy.forward(100)
        timmy.right(angle)



#Random walk
t.colormode(255)

def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    color = (r,g,b)
    return color

direction=[0,90,180,270]
timmy.pensize(15)
timmy.speed(0)


for _ in range(200):
    timmy.color(random_color())
    timmy.forward(30)
    timmy.setheading(random.choice(direction))

for shape_n in range(3,11):
    timmy.color(random_color())




# draw a spirograph design.

def draw_spirograph(size_gap):
    for _ in range(int(360/size_gap)):
        timmy.speed(0)
        timmy.circle(100)
        timmy.color(random_color())
        timmy.setheading(timmy.heading()+size_gap)
draw_spirograph(int(input("enter the gap size")))



colors=colorgram.extract('image.jpg',30)   #colorgram module for extract the color from images
def dor_colors():
    rgb_color=[]
    for color in colors:
        r= color.rgb.r
        g= color.rgb.g
        b= color.rgb.b
        tup = (r,g,b)

        rgb_color.append(tup)
        print(rgb_color)



screen = t.Screen()
screen.exitonclick()



