import sys
from PyQt5.QtWidgets import QApplication, QWidget, QFrame, QLabel, QLineEdit, QPushButton, QHBoxLayout, QVBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QFontDatabase

class Capito(QWidget):

    def __init__(self):

        super().__init__()
        self.setWindowTitle("Capito")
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
        
        

        # Defining Object Names
        self.balance_panel.setObjectName("balance_panel")
        self.current_balance_txt.setObjectName("current_balance_txt")
        self.balance_txt.setObjectName("balance_txt")

        # Setting style.qss file as the style sheet of this window
        with open("style.qss", "r") as file:
            self.setStyleSheet(file.read())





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
