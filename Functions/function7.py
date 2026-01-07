import math as m

def setup(self):
    a = 200 
    xy1 = (a * m.cos(2 * m.pi / 5 + m.pi / 2), a * m.sin(2 * m.pi / 5 + m.pi / 2))
    xy2 = (a * m.cos(4 * m.pi / 5 + m.pi / 2), a * m.sin(4 * m.pi / 5 + m.pi / 2))
    xy3 = (a * m.cos(6 * m.pi / 5 + m.pi / 2), a * m.sin(6 * m.pi / 5 + m.pi / 2))
    xy4 = (a * m.cos(8 * m.pi / 5 + m.pi / 2), a * m.sin(8 * m.pi / 5 + m.pi / 2))
    xy5 = (a * m.cos(10 * m.pi / 5 + m.pi / 2), a * m.sin(10 * m.pi / 5 + m.pi / 2))
    self.clear()
    self.create_line(xy1, xy3)
    self.create_line(xy3, xy5)
    self.create_line(xy5, xy2)
    self.create_line(xy2, xy4)
    self.create_line(xy4, xy1)
    self.create_line(xy1, xy2)
    self.create_line(xy2, xy3)
    self.create_line(xy3, xy4)
    self.create_line(xy4, xy5)
    self.create_line(xy5, xy1)
    self.update()

def round(self, iteration):
    
    self.update()