from math import *

def setup(self):
    self.add_point('r', [1, 0])
    self.add_point('u', [0, -1])
    self.add_point('l', [-1, 0])
    self.add_point('d', [0, 1])
    self.add_point('center', [0, 0])
    '''
    self.add_nontarget_connection('center', 'u')
    self.add_nontarget_connection('center', 'l')
    self.add_nontarget_connection('center', 'r')
    self.add_nontarget_connection('center', 'd')
    '''
    self.add_nontarget_connection('u', 'l')
    self.add_nontarget_connection('l', 'd')
    self.add_nontarget_connection('d', 'r')
    self.add_nontarget_connection('r', 'u')

def round(self, iteration):
    speed = 2
    if iteration == 0:
        for i in 'ulrd':
            point = self.coordinates[i].copy()
            new_point = i+str(iteration)
            self.add_point(new_point, point)
            self.add_nontarget_connection(new_point, i)
    if  0 < iteration < 180:
        directions = {
            'u': (0, -1),
            'd': (0, 1),
            'l': (-1, 0),
            'r': (1, 0)
            }
        for i in directions:
            point = self.coordinates[i].copy()
            new_point = i+str(iteration)
            previous_point = i+str(iteration-1)
            self.add_point(new_point, point)
            self.add_nontarget_connection(new_point, i)
            self.add_nontarget_connection(new_point, previous_point)
            self.delete_connection(i, previous_point)
            self.coordinates[i][0] += directions[i][0] * speed
            self.coordinates[i][1] += directions[i][1] * speed
    for i in range(1, iteration if iteration < 180 else 180):
        angle = pi / i
        for key in 'ulrd':
            x, y = self.coordinates[key+str(i)]
            self.coordinates[key+str(i)] = [x * cos(angle) - y * sin(angle), y * cos(angle) + x * sin(angle)]
    

    self.clear()
    for connector1 in self.connections:
        for connector2 in self.connections[connector1]:
            self.create_line(self.coordinates[connector1], self.coordinates[connector2], random_color=True) 
    self.update()