import math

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
    self.coordinates['u'][0] += 0 
    self.coordinates['u'][1] += -1
    self.coordinates['l'][0] += -1
    self.coordinates['l'][1] += 0
    self.coordinates['r'][0] += 1
    self.coordinates['r'][1] += 0
    self.coordinates['d'][0] += 0
    self.coordinates['d'][1] += 1

    directions = {
        'u': (0, -1),
        'd': (0, 1),
        'l': (-1, 0),
        'r': (1, 0)
        }
    if iteration != 0:
        speed = iteration
        amplitude = math.sin(iteration) * iteration
    else:
        speed = 0
        amplitude = 0

    for direction in ['u', 'l', 'd', 'r']:
        point = self.coordinates[direction].copy()
        if point[0] % 10 == 0 and point[0] != 0: 
            self.add_point(direction+str(iteration), point.copy())
            point[1] += amplitude
            point[0] -= speed * directions[direction][0]
            self.add_point(direction+'u'+str(iteration), point.copy())
            self.add_target_connection(direction+str(iteration), direction+'u'+str(iteration))
            point[1] -= amplitude * 2
            self.add_point(direction+'d'+str(iteration), point.copy())
            self.add_target_connection(direction+str(iteration), direction+'d'+str(iteration))
        if point[1] % 10 == 0 and point[1] != 0:
            self.add_point(direction+str(iteration), point.copy())
            point[0] += amplitude
            point[1] -= speed * directions[direction][1]
            self.add_point(direction+'r'+str(iteration), point.copy())
            self.add_target_connection(direction+str(iteration), direction+'r'+str(iteration))
            point[0] -= amplitude * 2
            self.add_point(direction+'l'+str(iteration), point.copy())
            self.add_target_connection(direction+str(iteration), direction+'l'+str(iteration))

    self.clear()
    for connector1 in self.connections:
        for connector2 in self.connections[connector1]:
            self.create_line(self.coordinates[connector1], self.coordinates[connector2], random_color=False) 
    self.update()