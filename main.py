import sys
from PyQt5.QtWidgets import QApplication, QWidget, QFrame, QLabel, QLineEdit, QPushButton, QRadioButton, QHBoxLayout, QVBoxLayout, QComboBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QFontDatabase, QIcon

class Capito(QWidget):

    def __init__(self):

        super().__init__()
        self.setWindowTitle("Capito")
        self.setWindowIcon(QIcon("money.png"))
        self.setFixedSize(569, 635)


        # Balance showing panel
        self.balance_panel = QFrame(self)
        self.balance_panel.setFrameShape(QFrame.StyledPanel)
        self.balance_panel.setGeometry(22, 47, 323, 54)

        self.balance_panel_x = QHBoxLayout(self.balance_panel)

        self.current_balance_txt = QLabel("Current Balance:", self.balance_panel)

        self.balance = 100000
        self.balance_txt = QLabel(f"Rs. {self.balance:,}", self.balance_panel)

        self.balance_panel_x.addWidget(self.current_balance_txt)
        self.balance_panel_x.addWidget(self.balance_txt)


        y = 142

        self.amount_label = QLabel("Amount", self)
        self.amount_label.move(28, y + 8)
        self.amount_box = QLineEdit(self)
        self.amount_box.move(83, y)
        self.date_label = QLabel("Date", self)
        self.date_label.move(200, y + 8)
        self.date_box = QLineEdit(self)
        self.date_box.move(234, y)
        self.time_label = QLabel("Time", self)
        self.time_label.move(370, y + 8)
        self.time_box = QLineEdit(self)
        self.time_box.move(405, y)
        self.toggle_button = QPushButton("AM", self)
        self.toggle_button.move(516, y + 4)
        self.toggle_button.setFixedSize(33, 20)
        self.toggle_button.clicked.connect(self.toggle_between)


        self.paid = QRadioButton("Paid", self)
        self.paid.move(28, 190)
        self.received = QRadioButton("Received", self)
        self.received.move(90, 190)
        

        # Defining Object Names
        self.balance_panel.setObjectName("balance_panel")
        self.current_balance_txt.setObjectName("current_balance_txt")
        self.balance_txt.setObjectName("balance_txt")
        self.amount_label.setObjectName("amount_label")
        self.amount_box.setObjectName("amount_box")
        self.date_label.setObjectName("date_label")
        self.date_box.setObjectName("date_box")
        self.time_label.setObjectName("time_label")
        self.time_box.setObjectName("time_box")
        self.toggle_button.setObjectName("toggle_button")
        self.paid.setObjectName("paid")
        self.received.setObjectName("received")


        # Setting style.qss file as the style sheet of this window
        with open("style.qss", "r") as file:
            self.setStyleSheet(file.read())

    def toggle_between(self):
            if self.toggle_button.text() == "AM":
                 self.toggle_button.setText("PM")
            else:
                 self.toggle_button.setText("AM")




capito = QApplication(sys.argv)

# Setting Font
roboto_path = "Fonts/Roboto/Roboto-Regular.ttf"
roboto_id = QFontDatabase.addApplicationFont(roboto_path)
font_families = QFontDatabase.applicationFontFamilies(roboto_id)
if font_families:
    roboto = QFont(font_families[0])
    capito.setFont(roboto)

window = Capito()
window.show()
sys.exit(capito.exec_())
