from turtle import Turtle


class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=3)
        self.goto(0, -200)

        self.moving_left = False
        self.moving_right = False

    def start_left(self):
        self.moving_left = True

    def stop_left(self):
        self.moving_left = False

    def start_right(self):
        self.moving_right = True

    def stop_right(self):
        self.moving_right = False

    def move(self):
        if self.moving_left and self.xcor() > -350:
            self.goto(self.xcor() - 7, self.ycor())
        if self.moving_right and self.xcor() < 350:
            self.goto(self.xcor() + 7, self.ycor())