from tkinter import Tk, Canvas
import random as rand

class Window(Tk):
    def __init__(self, width, height):
        Tk.__init__(self)
        self.width = width 
        self.height = height 
        self.canvas = Canvas(self, width=width, height=height)
        self.canvas.pack()

    def create_line(self, xy1, xy2, color='#ffffff', **vars):
        self.canvas.create_line(xy1[0], xy1[1], xy2[0], xy2[1], **vars, fill=color)

    def create_text(self, xy, text, **vars):
        self.canvas.create_text(xy[0], xy[1], text=text, **vars)

    def clear(self):
        self.canvas.delete('all')
        self.canvas.create_rectangle(0, 0, self.width, self.height, fill='#000000')
    
    def update(self):
        self.canvas.update()
        super(Window, self).update()