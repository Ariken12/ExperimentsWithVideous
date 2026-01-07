import math as m
import numpy as np


def filter_without_perspective(xyz, vision_matrix):
    matrix = np.array(vision_matrix[:-1:]) # np.linalg.inv(np.array(vision_matrix[:-1:]))
    vector = (np.array(xyz) ).dot(matrix) #+ np.array(vision_matrix[-1])
    return vector[0], vector[1]

def filter_with_perspective(xyz, vision_matrix):
    matrix = np.array(vision_matrix[:-1:]) # np.linalg.inv(np.array(vision_matrix[:-1:]))
    vector = (np.array(xyz) ).dot(matrix) #+ np.array(vision_matrix[-1])
    print(vector)
    ro = 1 / (1 - vector[2] * 0.006)
    return vector[0] * ro, vector[1] * ro

def setup(self):
    a = 10
    self.add_point('sqr1', (-a, -a, -a))
    self.add_point('sqr2', (-a, a, -a))
    self.add_point('sqr3', (a, a, -a))
    self.add_point('sqr4', (a, -a, -a))
    self.add_nontarget_connection('sqr1', 'sqr2')
    self.add_nontarget_connection('sqr2', 'sqr3')
    self.add_nontarget_connection('sqr3', 'sqr4')
    self.add_nontarget_connection('sqr4', 'sqr1')
    self.add_point('sqr5', (-a, -a, a))
    self.add_point('sqr6', (-a, a, a))
    self.add_point('sqr7', (a, a, a))
    self.add_point('sqr8', (a, -a, a))
    self.add_nontarget_connection('sqr5', 'sqr6')
    self.add_nontarget_connection('sqr6', 'sqr7')
    self.add_nontarget_connection('sqr7', 'sqr8')
    self.add_nontarget_connection('sqr8', 'sqr5')
    self.add_nontarget_connection('sqr5', 'sqr1')
    self.add_nontarget_connection('sqr6', 'sqr2')
    self.add_nontarget_connection('sqr7', 'sqr3')
    self.add_nontarget_connection('sqr8', 'sqr4')
    self.add_nontarget_connection('sqr6', 'sqr1')
    self.add_nontarget_connection('sqr7', 'sqr4')
    self.add_nontarget_connection('sqr5', 'sqr2')
    self.add_nontarget_connection('sqr8', 'sqr3')
    self.add_nontarget_connection('sqr1', 'sqr8')
    self.add_nontarget_connection('sqr5', 'sqr4')
    self.add_nontarget_connection('sqr6', 'sqr3')
    self.add_nontarget_connection('sqr2', 'sqr7')
    self.clear()
    

def round(self, iteration):
    a = 80
    #iteration = 15
    vision_point = (
        (1, 0, 0),
        (0, m.cos(-iteration / m.pi / 30), -m.sin(-iteration / m.pi / 30)),
        (0, m.sin(-iteration / m.pi / 30), m.cos(-iteration / m.pi / 30)),
        (0, 0, 0) 
    )
    filter = filter_with_perspective
    self.clear()
    for connector1 in self.connections:
        for connector2 in self.connections[connector1]:
            xy1 = filter(self.coordinates[connector1], vision_point)
            xy2 = filter(self.coordinates[connector2], vision_point)
            if xy1 == None or xy2 == None:
                continue
            self.create_line(xy1, xy2, random_color=False) 
    self.update()
    