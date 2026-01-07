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
    speed = 7
    amplitude = iteration

    for point in self.coordinates.copy():
        if point == 'u':
            first_point = point + str(iteration) + '#' + 'l'
            second_point = point + str(iteration) + '#' + 'r'
            third_point = point + str(iteration) + '#' + 'c'

            self.add_point(first_point, self.coordinates[point].copy())
            self.add_point(second_point, self.coordinates[point].copy())
            self.add_point(third_point, self.coordinates[point].copy())
            #some manipulations with coordinate of secondary points
            #_____________
            self.coordinates[first_point][0] += amplitude / 2
            self.coordinates[first_point][1] -= speed / 2
            self.coordinates[second_point][0] -= amplitude / 2
            self.coordinates[second_point][1] -= speed / 2
            self.coordinates[point][1] -= speed 
            #_____________
            self.add_target_connection(third_point, first_point)
            self.add_target_connection(third_point, second_point)
        if point == 'l':
            first_point = point + str(iteration) + '#' + 'u'
            second_point = point + str(iteration) + '#' + 'd'
            third_point = point + str(iteration) + '#' + 'c'
            
            self.add_point(first_point, self.coordinates[point].copy())
            self.add_point(second_point, self.coordinates[point].copy())
            self.add_point(third_point, self.coordinates[point].copy())
            #some manipulations with coordinate of secondary points
            #_____________
            self.coordinates[first_point][0] -= speed / 2
            self.coordinates[first_point][1] += amplitude / 2
            self.coordinates[second_point][0] -= speed / 2
            self.coordinates[second_point][1] -= amplitude / 2
            self.coordinates[point][0] -= speed
            #_____________
            self.add_target_connection(third_point, first_point)
            self.add_target_connection(third_point, second_point)
        if point == 'r':
            first_point = point + str(iteration) + '#' + 'u'
            second_point = point + str(iteration) + '#' + 'd'
            third_point = point + str(iteration) + '#' + 'c'
            
            self.add_point(first_point, self.coordinates[point].copy())
            self.add_point(second_point, self.coordinates[point].copy())
            self.add_point(third_point, self.coordinates[point].copy())
            #some manipulations with coordinate of secondary points
            #_____________
            self.coordinates[first_point][0] += speed / 2
            self.coordinates[first_point][1] -= amplitude / 2
            self.coordinates[second_point][0] += speed / 2
            self.coordinates[second_point][1] += amplitude / 2
            self.coordinates[point][0] += speed
            #_____________
            self.add_target_connection(third_point, first_point)
            self.add_target_connection(third_point, second_point)
        if point == 'd':
            first_point = point + str(iteration) + '#' + 'l'
            second_point = point + str(iteration) + '#' + 'r'
            third_point = point + str(iteration) + '#' + 'c'
            
            self.add_point(first_point, self.coordinates[point].copy())
            self.add_point(second_point, self.coordinates[point].copy())
            self.add_point(third_point, self.coordinates[point].copy())
            #some manipulations with coordinate of secondary points
            #_____________
            self.coordinates[first_point][0] += amplitude / 2
            self.coordinates[first_point][1] += speed / 2
            self.coordinates[second_point][0] -= amplitude / 2
            self.coordinates[second_point][1] += speed / 2
            self.coordinates[point][1] += speed
            #_____________
            self.add_target_connection(third_point, first_point)
            self.add_target_connection(third_point, second_point)
        #if len(point) > 1:
        if point[-1] == 'l':
            self.coordinates[point][0] += speed / 2
        if point[-1] == 'r':
            self.coordinates[point][0] -= speed / 2
        if point[-1] == 'u':
            self.coordinates[point][1] += speed / 2
        if point[-1] == 'd':
            self.coordinates[point][1] -= speed / 2
    alpha = pi / 180
    for key in self.coordinates:
        x, y = self.coordinates[key]
        self.coordinates[key] = [x * cos(alpha) - y * sin(alpha), y * cos(alpha) + x * sin(alpha)]

    self.clear()
    for connector1 in self.connections:
        for connector2 in self.connections[connector1]:
            self.create_line(self.coordinates[connector1], self.coordinates[connector2], random_color=True) 
    self.update()