class Relationship:
    def __init__(self):
        self.coordinates = {}
        '''
        key - identifier of point
        value - body of point
        '''
        self.graph = {}
        '''
        key - identifier of point
        value - identifiers of following ponts
        '''

    def add_point(self, id, x=0, y=0):
        if id in self.coordinates:
            raise KeyError('CustomError: id already exist')
        self.coordinates[id] = (x, y)
        self.graph[id] = []
        return 0
    
    def delete_point(self, id):
        self.coordinates.pop(id)
        self.graph.pop(id)
        for i in self.graph:
            if id in self.graph[i]:
                self.delete_connection(i, id)

    def add_target_connection(self, id1, id2):
        if id2 in self.graph[id1]:
            raise KeyError('CustomError: connection already exist')
        self.graph[id1].append(id2)

    def add_nontarget_connection(self, id1, id2):
        if id2 in self.graph[id1]:
            raise KeyError('CustomError: connection already exist')
        self.graph[id1].append(id2)
        if id1 in self.graph[id2]:
            raise KeyError('CustomError: connection already exist')
        self.graph[id2].append(id1)

    def delete_connection(self, id1, id2):
        if id2 in self.graph[id1]:
            self.graph[id1].remove(id2)
        if id1 in self.graph[id2]:
            self.graph[id2].remove(id1)
        if id1 not in self.graph[id2] and id2 not in self.graph[id1]: 
            raise KeyError('CustomError: connection doesnot exist')

    