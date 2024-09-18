from PyQt5.QtWidgets import QApplication, QWidget, QTextEdit, QLineEdit
from PyQt5.QtGui import QCursor, QPixmap

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My Application")
        self.setGeometry(100, 100, 400, 300)
        
        # Create QTextEdit widget
        self.text_edit = QTextEdit(self)
        self.text_edit.setGeometry(50, 50, 300, 150)
        
        # Load custom cursor
        cursor_pixmap = QPixmap("cursors/Text Select.png")
        cursor_pixmap = cursor_pixmap.scaled(40, 40)
        custom_cursor = QCursor(cursor_pixmap)
        
        # Set cursor for QTextEdit
        self.text_edit.setCursor(custom_cursor)
        
        # Set cursor for the QTextEdit's internal viewport
        self.text_edit.viewport().setCursor(custom_cursor)

app = QApplication([])
window = MyApp()
window.show()
app.exec_()
