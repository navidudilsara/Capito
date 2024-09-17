from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QColor, QPalette

class CustomTitleBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.setAutoFillBackground(True)
        self.setFixedHeight(30)  # Height of the custom title bar
        
        # Set the background color
        palette = QPalette()
        palette.setColor(QPalette.Background, QColor("#f0f0f5"))
        self.setPalette(palette)
        
        layout = QVBoxLayout()
        self.setLayout(layout)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Create title label
        self.title_label = QLabel('Custom Title Bar', self)
        self.title_label.setStyleSheet("color: #333; font-weight: bold;")
        layout.addWidget(self.title_label, alignment=Qt.AlignLeft | Qt.AlignVCenter)
        
        # Create custom buttons
        button_layout = QVBoxLayout()
        button_layout.setContentsMargins(0, 0, 0, 0)
        button_layout.setSpacing(0)
        layout.addLayout(button_layout)

        self.minimize_button = QPushButton(self)
        self.maximize_button = QPushButton(self)
        self.close_button = QPushButton(self)
        
        # Styling buttons
        button_styles = """
            QPushButton {
                width: 30px;
                height: 30px;
                border: none;
                border-radius: 15px;
                background-color: #e1e1e6;
                color: #333;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #c1c1c6;
            }
            QPushButton:pressed {
                background-color: #a1a1a6;
            }
        """
        self.minimize_button.setStyleSheet(button_styles)
        self.maximize_button.setStyleSheet(button_styles)
        self.close_button.setStyleSheet(button_styles)
        
        # Set button text/icons
        self.minimize_button.setText('–')
        self.maximize_button.setText('◻')
        self.close_button.setText('×')
        
        button_layout.addWidget(self.minimize_button)
        button_layout.addWidget(self.maximize_button)
        button_layout.addWidget(self.close_button)

        # Connect buttons to respective slots
        self.minimize_button.clicked.connect(self.minimize_window)
        self.maximize_button.clicked.connect(self.maximize_window)
        self.close_button.clicked.connect(self.close_window)

    def minimize_window(self):
        self.window().showMinimized()

    def maximize_window(self):
        if self.window().isMaximized():
            self.window().showNormal()
        else:
            self.window().showMaximized()

    def close_window(self):
        self.window().close()

class CustomMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowFlags(Qt.FramelessWindowHint)  # Remove default title bar
        self.setWindowTitle('macOS Styled Title Bar')
        self.setWindowIcon(QIcon('icon.png'))  # Set your custom icon
        
        self.custom_title_bar = CustomTitleBar(self)
        self.setMenuWidget(self.custom_title_bar)
        
        self.central_widget = QWidget(self)
        self.setCentralWidget(self.central_widget)
        layout = QVBoxLayout(self.central_widget)
        layout.addWidget(QLabel('Main Content Area'))

        # Dragging support
        self.drag_position = None

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()

    def mouseReleaseEvent(self, event):
        self.drag_position = None

# Run the application
app = QApplication([])
window = CustomMainWindow()
window.show()
app.exec_()
