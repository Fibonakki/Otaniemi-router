class Router:

    def __init__(self, network):
        self.network = network

    def allowed_nodes(self, allowed_types):
        nodes = set()

        for node, neighbours in self.network.neighbours.items():
            for neighbour, distance, speed_limit, link_type in neighbours:
                if link_type in allowed_types:
                    nodes.add(node)
                    nodes.add(neighbour)

        return nodes


    def nearest_allowed_node(self, xcoord, ycoord, allowed_types):

        allowed_nodes = self.allowed_nodes(allowed_types)

        closest_node = None
        min_distance = float('inf')

        for node in allowed_nodes:
            x, y = node
            distance = self.network.calculate_distance((xcoord, ycoord), node)

            if distance < min_distance:
                min_distance = distance
                closest_node = node

        return closest_node


    def find_shortest_or_fastest_path(self, start_x, start_y, end_x, end_y, route_type, allowed_types):

        start = self.nearest_allowed_node(start_x, start_y, allowed_types)
        end = self.nearest_allowed_node(end_x, end_y, allowed_types)

        if start is None or end is None:
            return None

        unknown_nodes = [start]
        previous_nodes = {}
        score = {start: 0}

        while unknown_nodes:
            current_node = min(unknown_nodes, key=lambda node: score[node])

            if current_node == end:
                return self.build_path(previous_nodes, current_node)

            unknown_nodes.remove(current_node)

            for neighbour, distance, speed_limit, link_type in self.network.neighbours[current_node]:
                if link_type not in allowed_types:
                    continue

                if route_type == 'fastest':
                    speed_metres_per_second = speed_limit / 3.6
                    weight = distance / speed_metres_per_second
                else:
                    weight = distance

                new_score = score[current_node] + weight

                if neighbour not in score or new_score < score[neighbour]:
                    previous_nodes[neighbour] = current_node
                    score[neighbour] = new_score

                    if neighbour not in unknown_nodes:
                        unknown_nodes.append(neighbour)

        return None


    def find_shortest_path(self, start_x, start_y, end_x, end_y):

        return self.find_shortest_or_fastest_path(start_x, start_y, end_x, end_y,
                                                  'shortest', {1, 2, 3, 4, 5, 6, 7 ,8})


    def build_path(self, previous_nodes, current_node):

        path = [current_node]

        while current_node in previous_nodes:
            current_node = previous_nodes[current_node]
            path.append(current_node)

        path.reverse()
        return path
























