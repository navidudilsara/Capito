from PyQt5.QtWidgets import QApplication, QPushButton, QWidget, QVBoxLayout

class ToggleButtonDemo(QWidget):
    def __init__(self):
        super().__init__()

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Create a QPushButton with default text "AM"
        self.toggle_button = QPushButton("AM", self)
        self.toggle_button.setStyleSheet("""
            QPushButton {
                font-size: 16px;
                padding: 10px 20px;
                border: 2px solid #0078d4;
                border-radius: 5px;
                background-color: #ffffff;
                color: #0078d4;
            }
            QPushButton:pressed {
                background-color: #0078d4;
                color: #ffffff;
            }
        """)
        
        # Connect button click event to toggle method
        self.toggle_button.clicked.connect(self.toggle_am_pm)
        
        layout.addWidget(self.toggle_button)
        self.setLayout(layout)
        
        self.setWindowTitle('AM/PM Toggle Button')

    def toggle_am_pm(self):
        if self.toggle_button.text() == "AM":
            self.toggle_button.setText("PM")
        else:
            self.toggle_button.setText("AM")

# Run the application
app = QApplication([])
demo = ToggleButtonDemo()
demo.show()
app.exec_()
