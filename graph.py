class Graph:
    def __init__(self):
        self.graph = {}

    def add_road(self, src, dest, distance, traffic):
        self.graph.setdefault(src, [])
        self.graph.setdefault(dest, [])
        self.graph[src].append((dest, distance, traffic))
        self.graph[dest].append((src, distance, traffic))

    def get_graph(self):
        return self.graph
