from turtle import Turtle

COLORS = ['yellow', 'green', 'orange', 'red']


class Brick(Turtle):
    def __init__(self, x, y, color):
        super().__init__()
        self.penup()
        self.shape("square")
        self.color(color)
        self.shapesize(stretch_wid=1, stretch_len=3)
        self.goto(x, y)


class BrickSetup:
    def __init__(self):
        self.bricks = []
        self.create_wall()

    def create_wall(self):
        start_x = -350
        start_y = 250

        # Loop through rows (different colors)
        for row_index, color in enumerate(COLORS):
            y_pos = start_y - (row_index * 30)  # Space rows 30 pixels apart

            # Loop across the screen horizontally
            for x_pos in range(start_x, 380, 70):  # Space columns 70 pixels apart
                new_brick = Brick(x_pos, y_pos, color)
                self.bricks.append(new_brick)