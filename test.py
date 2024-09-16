import sys
from PyQt5.QtWidgets import QApplication, QWidget, QFrame, QLabel
from PyQt5.QtCore import Qt

class Capito(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Capito")
        self.setFixedSize(569, 635)

        # Balance showing panel
        self.balance_panel = QFrame(self)
        self.balance_panel.setFrameShape(QFrame.StyledPanel)
        self.balance_panel.setGeometry(22, 47, 323, 54)

        # Initial balance
        self.balance = 0

        # Current balance label
        self.current_balance_txt = QLabel("Current Balance: ", self.balance_panel)
        
        # Set alignment for the text inside the label
        self.current_balance_txt.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)

        # Set the font size (optional, adjust as necessary)
        font = self.current_balance_txt.font()
        font.setPointSize(14)  # Example font size
        self.current_balance_txt.setFont(font)

        # Calculate Y position to vertically center the label in the panel
        panel_height = self.balance_panel.height()
        label_height = self.current_balance_txt.sizeHint().height()
        y = int((panel_height - label_height) / 2)

        # Set geometry with enough width to see alignment effects
        self.current_balance_txt.setGeometry(10, y, 200, label_height)

        # Defining Object Names (for applying styles if needed)
        self.balance_panel.setObjectName("balance_panel")
        self.current_balance_txt.setObjectName("current_balance_txt")

        # Setting style.qss file as the style sheet of this window (if you have one)
        with open("style.qss", "r") as file:
            self.setStyleSheet(file.read())

# Create and run the application
capito = QApplication(sys.argv)
window = Capito()
window.show()
sys.exit(capito.exec_())
