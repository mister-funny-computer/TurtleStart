import turtle

t = turtle.Turtle()

def move(x, y):
    t.up()
    t.goto(x, y)
    t.down()

def square():
    for i in range(4):
        t.forward(100)
        t.left(90)

def pickaxe():
    move(-400, -400)
    square()
    move(-300, -300)
    square()
    move(-200, -200)
    square()
    move(-100, -100)
    square()
    move(0, 0)
    square()
    move(100, 100)
    square()
    move(200, -100)
    square()
    move(200, 0)
    square()
    move(200, 100)
    square()
    move(100, 200)
    square()
    move(0, 200)
    square()
    move(-100, 200)
    square()

def pentagon():
    for i in range(5):
        t.forward(100)
        t.left(72)

def polygon(sides):
    n = 1
    for i in range(sides):
        t.forward(50)
        t.left(360/sides)
        print(n)
        print(sides * n / 100)
        n += 1

t.speed(10)
t.shape("turtle")

square()
move(150, -150)
pentagon()
move(150, 150)
polygon(8977687678677798787787897797987987)

t.screen.mainloop()




