import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QHBoxLayout, QVBoxLayout
from PyQt5.QtCore import Qt

class Capito(QWidget):

    def __init__(self):

        super().__init__()
        
        self.setWindowTitle("Capito")


capito = QApplication(sys.argv)
window = Capito()
window.show()
sys.exit(capito.exec_())
