import sys


import os

os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "1"
os.environ["QT_SCALE_FACTOR"] = "1"

from PyQt6.QtWidgets import QMainWindow, QApplication, QPushButton, \
    QLineEdit, QWidget, QLabel, QScrollArea, QComboBox, QCheckBox, QGraphicsTextItem
from PyQt6.QtGui import QPixmap

from Router import Router
from RoadNetwork import RoadNetwork
from Map import Map

class Window(QMainWindow):

    def __init__(self, roadnetwork, router):
        super().__init__()

        self.resize(430, 700)

        scroll_area = QScrollArea(self)
        self.setCentralWidget(scroll_area)

        container = QWidget()
        container.setFixedSize(400, 900)

        scroll_area.setWidget(container)
        scroll_area.setWidgetResizable(False)

        self.coordinate_warning = QLabel('Use E, N coordinates where E = x (~379000, and N = y (~6670000)', container)
        self.coordinate_warning.setGeometry(20, 690, 410, 30)
        self.coordinate_warning.setStyleSheet('color: white; font-size: 10px; font-weight:bold')

        self.length_label = QLabel('Path length in metres:', container)
        self.length_label.setGeometry(20, 850, 200, 40)
        self.length_label.setStyleSheet('color: black; background-color: white; font-size: 12px; font-weight:bold')

        self.background = QLabel(container)
        self.background.setPixmap(QPixmap('Otaniemi_router_background_blue.png'))
        self.background.setGeometry(0, 0, 400, 900)
        self.background.setScaledContents(True)

        self.mapview = Map(roadnetwork, router, self.length_label)
        self.mapview.setParent(container)
        self.mapview.setGeometry(17, 255, 365, 330)

        self.user_n_start = QLineEdit(container)
        self.user_n_start.setGeometry(37, 620, 135, 60)
        self.user_n_start.setPlaceholderText('Start N coordinate.')

        self.user_e_start = QLineEdit(container)
        self.user_e_start.setGeometry(33, 750, 121, 60)
        self.user_e_start.setPlaceholderText('Start E coordinate.')

        self.user_n_end = QLineEdit(container)
        self.user_n_end.setGeometry(233, 620, 121, 60)
        self.user_n_end.setPlaceholderText('End N coordinate.')

        self.user_e_end = QLineEdit(container)
        self.user_e_end.setGeometry(233, 750, 121, 60)
        self.user_e_end.setPlaceholderText('End E coordinate.')

        self.run_button = QPushButton('Run the program', container)
        self.run_button.setGeometry(260, 850, 120, 40)
        self.run_button.clicked.connect(self.run_router)

        self.route_type_field = QComboBox(container)
        self.route_type_field.addItems(['shortest', 'fastest'])
        self.route_type_field.setGeometry(200, 210, 130, 30)

        self.light_traffic = QCheckBox('Light', container)
        self.light_traffic.setGeometry(37, 210, 150, 30)
        self.light_traffic.setChecked(True)

        self.heavy_traffic = QCheckBox('Heavy', container)
        self.heavy_traffic.setGeometry(120, 210, 150, 30)
        self.heavy_traffic.setChecked(True)

        self.route_type_field.currentTextChanged.connect(self.update_route_options)
        self.light_traffic.stateChanged.connect(self.update_route_options)
        self.heavy_traffic.stateChanged.connect(self.update_route_options)

        self.update_route_options()

        #self.background.lower()
        self.length_label.raise_()
        self.route_type_field.raise_()


        self.show()

    def run_router(self):

        try:
            start_x = float(self.user_e_start.text())
            start_y = float(self.user_n_start.text())
            end_x = float(self.user_e_end.text())
            end_y = float(self.user_n_end.text())

        except ValueError:
            self.length_label.setText('Give coordinates as numbers.')
            return

        allowed_types = self.select_link_type()

        if not allowed_types:
            self.length_label.setText('Select at least one road type')
            return

        route_type = self.route_type_field.currentText()

        self.mapview.show_route_from_coordinates(start_x, start_y, end_x, end_y, route_type, allowed_types)

    def select_link_type(self):
        link_types = set()

        if self.light_traffic.isChecked():
            link_types.add(8)

        if self.heavy_traffic.isChecked():
            link_types.update({1, 2, 3, 4,5,6, 7})

        return link_types

    def update_route_options(self):
        self.mapview.set_route_options(self.route_type_field.currentText(), self.select_link_type())



if __name__ == '__main__':
    app = QApplication(sys.argv)

    roadnetwork = RoadNetwork('otaniemi_roads.csv')
    roadnetwork.build_graph()

    router = Router(roadnetwork)

    window = Window(roadnetwork, router)
    sys.exit(app.exec())




