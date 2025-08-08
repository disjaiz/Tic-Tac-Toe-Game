#  ============================================TIC TAC TOE ===============================================
from turtle import *

def move_right():
    right(90)
    forward(100)

tim =  Turtle()
player1 = Turtle()
player2 = Turtle(shape="triangle", visible= False)

player1.color("red")
player2.color("green")

screen = Screen()
screen.title("tic-tac-toe")

tim.teleport(-150, 150)
tim.speed(20)


def right_forward100():
    tim.right(90)
    tim.forward(100)

def right_forward300():
    tim.right(90)
    tim.forward(300)

def left_forward_100_300():
    tim.left(90)
    tim.forward(100)
    tim.left(90)
    tim.forward(300)

# make square
tim.forward(300)
right_forward300()
right_forward300()
right_forward300()

# MAKE INSIDE LINES
right_forward100()
right_forward300()
left_forward_100_300()
right_forward100()
right_forward100()
right_forward300()
left_forward_100_300()


screen.onkey(move_right,"Up")


screen.exitonclick()
screen.mainloop()