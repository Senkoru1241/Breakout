from turtle import Screen

class GameScreen:
    def __init__(self):
        self.screen = Screen()
        self.screen.bgcolor("black")
        self.screen.setup(width=800, height=600)
        self.screen.title("Breakout")
        self.screen.tracer(0)

    def mainloop(self):
        self.screen.mainloop()