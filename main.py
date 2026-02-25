from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *

stylesheet="""

"""


class MainScreen(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chat App")


        layout=QHBoxLayout()

        # self.red_value_slider=QSlider(Qt.Orientation.Horizontal)
        # self.red_value_slider.setRange(0,255)
        # self.red_value_slider.setSingleStep(5)
        # self.red_value_slider.setObjectName("red")
        # self.red_value_slider.valueChanged.connect(self.set_red)
        # layout.addWidget(self.red_value_slider)


        # self.color_output=QPushButton()
        # self.update_button_color()

        # self.color_output.clicked.connect(self.output_color)
        # layout.addWidget(self.color_output)

        container=QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
        self.setFixedSize(QSize(300,150))


        


app=QApplication([])
scherm=MainScreen()
app.setStyleSheet(stylesheet)

scherm.show()
app.exec()

