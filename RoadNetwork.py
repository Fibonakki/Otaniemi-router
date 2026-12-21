from RoadNetWorkBuilder import roads_from_csv

class RoadNetwork:

    def __init__(self, filename=None):
        if filename is not None:
            self.roads = roads_from_csv(filename)
        else:
            self.roads = []
        self.nodes = []
        self.neighbours = {}


    def calculate_distance(self, node1, node2):
        x1, y1 = node1
        x2, y2 = node2
        distance = ((x2 - x1)**2 + (y2 - y1) ** 2) ** 0.5
        return distance


    def nearest_node(self, xcoord, ycoord):

        closest_node = None
        min_distance = float('inf')

        for node in self.nodes:
            x, y = node
            distance = ((x - xcoord)**2 + (y - ycoord) **2) ** 0.5

            if distance < min_distance:
                min_distance = distance
                closest_node = node

        return closest_node


    def add_road(self, node1, node2, distance, speed_limit, link_type):
        if node1 not in self.neighbours:
            self.neighbours[node1] = []
        if node2 not in self.neighbours:
            self.neighbours[node2] = []

        self.neighbours[node2].append((node1, distance, speed_limit, link_type))
        self.neighbours[node1].append((node2, distance, speed_limit, link_type))


    def build_graph(self):
        for road in self.roads:
            coords = road.coordinates

            for i in range(len(coords) - 1):
                first_node = coords[i]
                second_node = coords[i + 1]

                if first_node not in self.nodes:
                    self.nodes.append(first_node)

                if second_node not in self.nodes:
                    self.nodes.append(second_node)

                distance = self.calculate_distance(first_node, second_node)
                self.add_road(first_node, second_node, distance, road.speed_limit, road.link_type)


