from PyQt6.QtWidgets import QGraphicsView, QGraphicsScene
from PyQt6.QtGui import QPen, QColor, QBrush
from PyQt6.QtCore import QTimer

class Map(QGraphicsView):

    def __init__(self, roadnetwork, router, length_label=None):
        super().__init__()

        self.scene = QGraphicsScene()
        self.setScene(self.scene)

        self.roadnetwork = roadnetwork
        self.router = router

        self.length_label = length_label

        self.min_x = 0
        self.max_y = 0
        self.max_x = 0
        self.min_y = 0

        self.route_type = 'shortest'
        self.allowed_types = {1, 2, 3, 4,5 ,6 ,7, 8}

        self.len_text = None

        self.user_clicked_points = []
        self.clicked_point_items = []
        self.route_items = []
        self.route_visible = True

        self.blinker = QTimer()
        self.blinker.timeout.connect(self.blink_path)

        self.calculate_bounds()
        self.roads()


    def set_route_options(self, route_type, allowed_types):
        self.route_type = route_type
        self.allowed_types = allowed_types


    def roads(self):

        pen = QPen(QColor('black'))
        pen.setWidth(1)

        for road in self.roadnetwork.roads:
            coords = road.coordinates

            for i in range(len(coords) -1):
                x1, y1 = self.map_to_scene_coords(*coords[i])
                x2, y2 = self.map_to_scene_coords(*coords[i + 1])

                self.scene.addLine(x1, y1, x2, y2, pen)


    def calculate_bounds(self):
        coordinates_list = []

        for road in self.roadnetwork.roads:
            coordinates_list.extend(road.coordinates)

        xs = [coord[0] for coord in coordinates_list]
        ys = [coord[1] for coord in coordinates_list]

        self.min_x = min(xs)
        self.max_x = max(xs)
        self.max_y = max(ys)
        self.min_y = min(ys)


    def map_to_scene_coords(self, x, y):
        return x - self.min_x, self.max_y - y


    def scene_to_map_coords(self, x, y):
        return x + self.min_x, self.max_y - y


    def draw_user_clicked_point(self, x, y):
        pen = QPen(QColor('green'))
        pen.setWidth(2)
        brush = QBrush(QColor('green'))

        point = self.scene.addEllipse(x - 2, y-2, 4, 4, pen, brush)
        self.clicked_point_items.append(point)


    def mousePressEvent(self, event):
        scene_map = self.mapToScene(event.pos())
        scene_x = scene_map.x()
        scene_y = scene_map.y()

        map_x, map_y = self.scene_to_map_coords(scene_x, scene_y)

        if len(self.user_clicked_points) == 2:
            self.clear_path()

        self.user_clicked_points.append((map_x,map_y))
        self.draw_user_clicked_point(scene_x, scene_y)

        if len(self.user_clicked_points) == 2:
            start_x, start_y = self.user_clicked_points[0]
            end_x, end_y = self.user_clicked_points[1]
            self.show_route_from_coordinates(start_x, start_y, end_x, end_y, self.route_type, self.allowed_types)

        print(f'You clicked points: {map_x, map_y}')


    def draw_route(self, path):
        pen = QPen(QColor('pink'))
        pen.setWidth(4)

        for i in range(len(path) -1):

            x1, y1 = self.map_to_scene_coords(*path[i])
            x2, y2 = self.map_to_scene_coords(*path[i+1])

            line = self.scene.addLine(x1, y1, x2, y2, pen)
            self.route_items.append(line)


    def blink_path(self):
        self.route_visible = not self.route_visible

        for item in self.route_items:
            item.setVisible(self.route_visible)


    def clear_path(self):
        self.blinker.stop()

        for item in self.route_items:
            self.scene.removeItem(item)

        for item in self.clicked_point_items:
            self.scene.removeItem(item)

        if self.len_text is not None:
            self.scene.removeItem(self.len_text)
            self.len_text = None

        self.route_items = []
        self.route_visible = True
        self.user_clicked_points = []
        self.clicked_point_items = []


    def path_length(self, path):

        total = 0

        for i in range(len(path) -1):
            total += self.roadnetwork.calculate_distance(path[i], path[i+1])

        return total


    def show_route_from_coordinates(self, start_x, start_y, end_x, end_y, route_type=None, allowed_types=None, clear_first=True):
        if clear_first:
            self.clear_path()

        if route_type is None:
            route_type = self.route_type

        if allowed_types is None:
            allowed_types = self.allowed_types

        path= self.router.find_shortest_or_fastest_path(start_x, start_y, end_x, end_y, route_type, allowed_types)

        if path is None:
            if self.length_label is not None:
                self.length_label.setText('There is no route available with selected route types.')
            return

        length = self.path_length(path)

        self.length_label.setText(f'Path length in metres: {length:.2f}')

        self.draw_route(path)
        self.blinker.start(1000)




