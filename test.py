import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTextEdit, QVBoxLayout
from PyQt5.QtGui import QPalette, QColor

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QTextEdit Placeholder Example")
        self.setFixedSize(600, 400)

        layout = QVBoxLayout(self)
        self.description_box = QTextEdit(self)
        self.description_box.setPlaceholderText("max 100 characters")
        self.description_box.setFixedSize(521, 82)

        # Adjust placeholder text color using QPalette
        palette = self.description_box.palette()
        palette.setColor(QPalette.Disabled, QPalette.Text, QColor(255, 255, 255, 110))  # Adjust color here
        self.description_box.setPalette(palette)

        layout.addWidget(self.description_box)
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())
