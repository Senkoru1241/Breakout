import time
from ball import Ball
from paddle import Paddle
from bricks import BrickSetup
from screen import GameScreen

screen = GameScreen()
paddle = Paddle()
ball = Ball()
brick = BrickSetup()

screen.screen.listen()

# Left arrow and 'A' key bindings (Press & Release)
screen.screen.onkeypress(paddle.start_left, "Left")
screen.screen.onkeyrelease(paddle.stop_left, "Left")
screen.screen.onkeypress(paddle.start_left, "a")
screen.screen.onkeyrelease(paddle.stop_left, "a")

# Right arrow and 'D' key bindings (Press & Release)
screen.screen.onkeypress(paddle.start_right, "Right")
screen.screen.onkeyrelease(paddle.stop_right, "Right")
screen.screen.onkeypress(paddle.start_right, "d")
screen.screen.onkeyrelease(paddle.stop_right, "d")

while True:
    time.sleep(0.01)
    screen.screen.update()

    ball.move()
    paddle.move()

    # wall collision detection

    # top
    if ball.ycor() > 290 and ball.y_move > 0:
        ball.sety(290)
        ball.bounce_y()

    # bottom + when missed
    elif ball.ycor() < -290:
        time.sleep(0.5)
        ball.goto(0, 0)
        ball.bounce_y()

    # right
    if ball.xcor() > 390 and ball.x_move > 0:
        ball.setx(390)
        ball.bounce_x()

    # left
    if ball.xcor() < -390 and ball.x_move < 0:
        ball.setx(-390)
        ball.bounce_x()

    # paddle collision
    if ball.distance(paddle) < 50 and ball.ycor() < -180 and ball.y_move < 0:
        ball.sety(-180)
        ball.bounce_y()

    # brick collision
    for b in brick.bricks[:]:
        if ball.distance(b) < 35:
            b.hideturtle()
            brick.bricks.remove(b)
            ball.bounce_y()
            break