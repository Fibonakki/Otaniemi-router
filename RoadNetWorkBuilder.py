import csv


class Edge:
    def __init__(self, edge_id, speed_limit, link_type, coordinates):
        self.edge_id = edge_id
        self.speed_limit = speed_limit
        self.link_type = link_type
        self.coordinates = coordinates


def roads_from_csv(filename):

    roads = []

    with open(filename, 'r', newline='') as file:

        reader = csv.reader(file)
        next(reader)

        for row in reader:
            edge_id = row[0]
            speed_limit = int(row[1])
            link_type = int(row[2])

            coordinates = []
            for coord in row[3:]:
                x_1, y_1 = coord.split()
                x = float(x_1)
                y = float(y_1)
                coordinates.append((x, y))

            road = Edge(edge_id, speed_limit, link_type, coordinates)
            roads.append(road)

    return roads


