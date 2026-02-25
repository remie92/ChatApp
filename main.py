from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *

from message import Message

stylesheet="""
    QWidget {
        background-color: rgb(50,50,100);
        border-color: rgb(100,100,200);
    }
    QWidget#message {
        border-style: outset;
        border-width: 2px;
    }
"""


class MainScreen(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chat App")


        layout=QHBoxLayout()    #Main layout of the app

        chat_layout=QVBoxLayout()   #Visual of the messages
        message_list=[]     #List of all messages in current place

        message_list.append(Message("Remie","haii!"))
        message_list.append(Message("Remie","Ik ben ff de chat app aan het testen, of de UI ervan als ik specifiek moet zijn. Kijken of ie lange teksten enzo aan kan en hoeveel!"))
        message_list.append(Message("Blahaj","Ook meerdere personen :3"))
        message_list.append(Message("Remie","ja, dat ook. Nu nog ff wat meer berichtjes toevoegen om dat te testen"))
        message_list.append(Message("Blahaj","Wat testen?"))
        message_list.append(Message("Remie","Kijken of het scrollen werkt!"))
        message_list.append(Message("Blahaj","Kan ik wat emojis toevoegen?"))
        message_list.append(Message("Remie","Ja hoor, kijken wat ie doet"))
        message_list.append(Message("Blahaj","🦈"))
        message_list.append(Message("Remie","Hehe, haai"))
        message_list.append(Message("Blahaj","De beste emoji!"))
        message_list.append(Message("Remie","Dat zeker weten! "))

        

        for message in message_list:
            container=QWidget(objectName="message")
            container.setMinimumWidth(400)
            container.setMaximumWidth(1000)
            message_layout=QVBoxLayout()
            name=QLabel(message.get_person())
            name.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            text=QLabel(message.get_message())
            text.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            text.setWordWrap(True)
            text.setMinimumWidth(380)
            text.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
            
            message_layout.addWidget(name)
            message_layout.addWidget(text)
            message_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
            container.setLayout(message_layout)
            chat_layout.addWidget(container)


        


        chat_layout.setAlignment(Qt.AlignmentFlag.AlignBottom)

        chat_scroll_area=QScrollArea()
        chat_widget=QWidget()
        chat_widget.setLayout(chat_layout)
        chat_scroll_area.setWidget(chat_widget)
        chat_scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        #chat_scroll_area.verticalScrollBar().setMaximum(999999)
       
            
        text_input_layout=QHBoxLayout()
        text_input=QTextEdit()
        text_input_send=QPushButton("Send Message!")
        text_input.setMinimumSize(QSize(400,100))
        text_input.setMaximumHeight(100)
        text_input_layout.addWidget(text_input)
        text_input_layout.addWidget(text_input_send)

        middle_layout=QVBoxLayout()
        middle_layout.addWidget(chat_scroll_area)
        middle_layout.addLayout(text_input_layout)


        layout.addLayout(middle_layout)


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
        chat_scroll_area.verticalScrollBar().setValue(chat_scroll_area.verticalScrollBar().maximum()+1000)
        #self.setFixedSize(QSize(300,150))


        


app=QApplication([])
scherm=MainScreen()
app.setStyleSheet(stylesheet)

scherm.show()
app.exec()

