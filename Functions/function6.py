import math as m
import numpy as np

def setup(self):
    a = 40
    x = np.arange(-a, a, 0.1)
    y1 = (a ** 2 - x ** 2) ** 0.5
    y2 = -(a ** 2 - x **2) ** 0.5
    self.add_point('f110', (x[0], y1[0]))
    for i in range(1, len(x)):
        self.add_point('f11'+str(i), (x[i], y1[i]))
        self.add_nontarget_connection('f11'+str(i), 'f11'+str(i-1))
    self.add_point('f120', (x[0], y2[0]))
    self.add_nontarget_connection('f120', 'f110')
    for i in range(1, len(x)):
        self.add_point('f12'+str(i), (x[i], y2[i]))
        self.add_nontarget_connection('f12'+str(i), 'f12'+str(i-1))
    self.add_nontarget_connection('f11'+str(len(y1)-1), 'f12'+str(len(y2)-1))
    x = np.arange(0, a, 0.1)
    y = ((a / 2) ** 2 - (x - a / 2) ** 2) ** 0.5
    self.add_point('f210', (x[0], y[0]))
    for i in range(1, len(x)):
        self.add_point('f21'+str(i), (x[i], y[i]))
        self.add_nontarget_connection('f21'+str(i), 'f21'+str(i-1))
    self.add_point('f220', (-x[0], -y[0]))
    for i in range(1, len(x)):
        self.add_point('f22'+str(i), (-x[i], -y[i]))
        self.add_nontarget_connection('f22'+str(i), 'f22'+str(i-1))
    self.add_nontarget_connection('f210', 'f220')
    x = np.arange(a/3, 2*a/3, 0.1)
    y1 = ((a / 6) ** 2 - (x - a / 2) ** 2) ** 0.5
    y2 = -((a / 6) ** 2 - (x - a / 2) ** 2) ** 0.5
    self.add_point('f310', (x[0], y1[0]))
    for i in range(1, len(x)):
        self.add_point('f31'+str(i), (x[i], y1[i]))
        self.add_nontarget_connection('f31'+str(i), 'f31'+str(i-1))
    self.add_point('f320', (x[0], y2[0]))
    self.add_nontarget_connection('f320', 'f310')
    for i in range(1, len(x)):
        self.add_point('f32'+str(i), (x[i], y2[i]))
        self.add_nontarget_connection('f32'+str(i), 'f32'+str(i-1))
    self.add_nontarget_connection('f31'+str(len(y1)-1), 'f32'+str(len(y2)-1))
    x = np.arange(a/3, 2*a/3, 0.1)
    y1 = ((a / 6) ** 2 - (x - a / 2) ** 2) ** 0.5
    y2 = -((a / 6) ** 2 - (x - a / 2) ** 2) ** 0.5
    self.add_point('f410', (-x[0], -y1[0]))
    for i in range(1, len(x)):
        self.add_point('f41'+str(i), (-x[i], -y1[i]))
        self.add_nontarget_connection('f41'+str(i), 'f41'+str(i-1))
    self.add_point('f420', (-x[0], -y2[0]))
    self.add_nontarget_connection('f420', 'f410')
    for i in range(1, len(x)):
        self.add_point('f42'+str(i), (-x[i], -y2[i]))
        self.add_nontarget_connection('f42'+str(i), 'f42'+str(i-1))
    self.add_nontarget_connection('f41'+str(len(y1)-1), 'f42'+str(len(y2)-1))

    

def round(self, iteration):
    parameter = 1.1 ** (m.sin(iteration/10) * 1.2)
    for key in self.coordinates:
        x, y = self.coordinates[key]
        self.coordinates[key] = [x * parameter, y * parameter]
    alpha = 1 / 10
    for key in self.coordinates:
        x, y = self.coordinates[key]
        self.coordinates[key] = [x * m.cos(alpha) - y * m.sin(alpha), y * m.cos(alpha) + x * m.sin(alpha)]

    self.clear()
    for connector1 in self.connections:
        for connector2 in self.connections[connector1]:
            self.create_line(self.coordinates[connector1], self.coordinates[connector2], random_color=False) 
    self.update()