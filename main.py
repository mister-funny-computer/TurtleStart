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



t.screen.mainloop()




