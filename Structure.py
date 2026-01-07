class Relationship:
    def __init__(self):
        self.coordinates = {}
        '''
        key - identifier of point
        value - body of point
        '''
        self.connections = {}
        '''
        key - identifier of point
        value - identifiers of following ponts
        '''

    def clear(self):
        self.coordinates = {}
        self.connections = {}

    def add_point(self, id, value):
        if id in self.coordinates:
            raise Exception(f'CustomError: id {id} already exist')
        self.coordinates[id] = value
        self.connections[id] = []
        return 0
    
    def delete_point(self, id):
        self.coordinates.pop(id)
        self.connections.pop(id)
        for i in self.connections:
            if id in self.connections[i]:
                self.delete_connection(i, id)

    def add_target_connection(self, id1, id2):
        if id2 in self.connections[id1]:
            raise Exception('CustomError: connection already exist')
        self.connections[id1].append(id2)

    def add_nontarget_connection(self, id1, id2):
        if id2 in self.connections[id1]:
            raise Exception('CustomError: connection already exist')
        self.connections[id1].append(id2)
        if id1 in self.connections[id2]:
            raise Exception('CustomError: connection already exist')
        self.connections[id2].append(id1)

    def delete_connection(self, id1, id2):
        if id2 in self.connections[id1]:
            self.connections[id1].remove(id2)
        if id1 in self.connections[id2]:
            self.connections[id2].remove(id1)

    