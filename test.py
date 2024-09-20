from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QDateEdit
from PyQt5.QtCore import Qt

class DateEditExample(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Styled DateEdit Example")
        self.setFixedSize(300, 200)

        layout = QVBoxLayout(self)

        # Create QDateEdit
        self.date_edit = QDateEdit(self)
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        self.date_edit.setCalendarPopup(True)

        # Set styles
        self.date_edit.setStyleSheet("""
            QDateEdit {
                background-color: #3B3B3B; /* Change this color for DateEdit background */
                color: white; /* Text color */
                border: 2px solid #677941; /* Border color */
                border-radius: 10px; /* Rounded corners */
                padding: 5px; /* Padding inside the widget */
            }
            QCalendarWidget {
                background-color: white; /* Change this color for Calendar background */
                color: black; /* Calendar text color */
            }
            QCalendarWidget QToolButton {
                background-color: #4A4A4A; /* Tool button background */
                color: white; /* Tool button text color */
                border: none; /* No border */
            }
            QCalendarWidget QToolButton:hover {
                background-color: #677941; /* Hover color */
            }
            QCalendarWidget QToolButton:pressed {
                background-color: #3E3E3E; /* Pressed color */
            }
        """)

        layout.addWidget(self.date_edit)

if __name__ == "__main__":
    app = QApplication([])
    window = DateEditExample()
    window.show()
    app.exec_()
