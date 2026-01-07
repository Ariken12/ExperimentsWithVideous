from GUI import Window
from Structure import Relationship
from time import sleep
from OpenCV import VideoWriter
import random as rand

from Functions import function8 as function

WIDTH = 1920
HEIGHT = 1080

NAME_OF_VIDEO = 'video.mp4'
FPS = 30
TIME = 60     # time in seconds
FILE_WITH_FUNCTION = function

def randomcolor():
    global rand
    a = str(hex(int(rand.randint(0, 16777215)))).replace('0x', '')
    while len(a) < 6:
        a = '0' + a
    return '#' + a

class Main(VideoWriter, Window, Relationship):
    def __init__(self, width, height, name_of_video, fps):
        VideoWriter.__init__(self, name_of_video, fps, (width, height))
        Window.__init__(self, width, height)
        Relationship.__init__(self)
        self.setup = FILE_WITH_FUNCTION.setup
        self.round = FILE_WITH_FUNCTION.round

    def main(self):
        self.setup(self)
    
        for i in range(TIME * FPS): # if fps = 30: 15sec is 450, 60sec is 1800
            if i % FPS == 0:
                print(i, ':', TIME * FPS)
            self.round(self, i)
            #sleep(1 / (TIME * FPS))
        self.release()

    def create_line(self, xy1, xy2, color='#ffffff', random_color=False, **vars):
        if random_color:
            color = randomcolor()
        colorhex = (int(color[1:3:], 16), int(color[3:5:], 16), int(color[5:7:], 16))
        xy1 = (int(xy1[0]) + self.width // 2, int(xy1[1]) + self.height // 2)
        xy2 = (int(xy2[0]) + self.width // 2, int(xy2[1]) + self.height // 2)
        VideoWriter.create_line(self, xy1, xy2, colorhex)
        Window.create_line(self, xy1, xy2, color)

    def create_dot(self, xy, color, random_color=False, **vars):
        self.create_line(xy, xy, color, random_color, **vars)


    def clear(self):
        VideoWriter.clear(self)
        Window.clear(self)
        Relationship.clear(self)

    def update(self):
        VideoWriter.update(self)
        Window.update(self)

def main():
    main = Main(WIDTH, HEIGHT, NAME_OF_VIDEO, FPS)
    main.main()

if __name__ == '__main__':
    main()
