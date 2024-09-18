from PyQt5.QtWidgets import QApplication, QTextEdit, QWidget
from PyQt5.QtGui import QCursor, QPixmap

class TestApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Test App")
        self.setGeometry(100, 100, 600, 400)
        
        # Create QTextEdit widget
        self.text_edit = QTextEdit(self)
        self.text_edit.setGeometry(50, 50, 500, 300)
        
        # Set custom cursor
        cursor_pixmap = QPixmap("cursors/Text Select.png")
        cursor_pixmap = cursor_pixmap.scaled(40, 40)
        self.text_edit.setCursor(QCursor(cursor_pixmap))

app = QApplication([])
window = TestApp()
window.show()
app.exec_()
