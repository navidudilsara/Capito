from PyQt5.QtWidgets import QApplication, QLabel, QPushButton, QVBoxLayout, QWidget, QStackedWidget, QHBoxLayout

class MoneyManagementApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # Create a QStackedWidget to manage different pages
        self.stack = QStackedWidget()

        # Create the "main" page with the button
        main_page = QWidget()
        main_layout = QVBoxLayout()

        balance_label = QLabel('Current Balance: Rs. 10,000', self)
        manual_adjust_button = QPushButton('Adjust balance manually', self)
        manual_adjust_button.clicked.connect(self.open_manual_adjust_page)

        main_layout.addWidget(balance_label)
        main_layout.addWidget(manual_adjust_button)
        main_page.setLayout(main_layout)

        # Create the "manual balance adjustment" page
        adjust_page = QWidget()
        adjust_layout = QVBoxLayout()

        back_button = QPushButton('← Back', self)  # Back button to return to the main page
        back_button.clicked.connect(self.go_back)

        adjust_label = QLabel('Adjust Balance Page', self)
        adjust_layout.addWidget(back_button)
        adjust_layout.addWidget(adjust_label)
        adjust_page.setLayout(adjust_layout)

        # Add pages to the stack
        self.stack.addWidget(main_page)
        self.stack.addWidget(adjust_page)

        # Set up the layout for the main window
        main_window_layout = QVBoxLayout()
        main_window_layout.addWidget(self.stack)
        self.setLayout(main_window_layout)

        # Show the first (main) page
        self.stack.setCurrentIndex(0)

    def open_manual_adjust_page(self):
        # Switch to the manual balance adjustment page
        self.stack.setCurrentIndex(1)

    def go_back(self):
        # Switch back to the main page
        self.stack.setCurrentIndex(0)

if __name__ == '__main__':
    app = QApplication([])
    window = MoneyManagementApp()
    window.show()
    app.exec_()
