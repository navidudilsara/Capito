import sys
from PyQt5.QtWidgets import QApplication, QWidget, QSizePolicy, QFrame, QLabel, QLineEdit, QTextEdit, QScrollArea, QPushButton, QRadioButton, QButtonGroup, QHBoxLayout, QVBoxLayout, QComboBox, QDateEdit, QCalendarWidget, QMessageBox
from PyQt5.QtCore import Qt, QDate, QSize
from PyQt5.QtGui import QFont, QFontDatabase, QIcon, QPalette, QColor, QCursor, QPixmap, QIntValidator


class Capito(QWidget):

    def __init__(self):

        super().__init__()
        self.setWindowTitle("Capito")
        self.setWindowIcon(QIcon("money.png"))
        self.setFixedSize(569, 635)

        # Cursors
        cursor = QPixmap("cursors/Normal Select.png")
        cursor = cursor.scaled(35, 35)
        link_cursor = QPixmap("cursors/Link Select.png")
        link_cursor = link_cursor.scaled(35, 35)
        type_cursor = QPixmap("cursors/Text Select.png")
        type_cursor = type_cursor.scaled(35, 35)


        self.setCursor(QCursor(cursor))


        # Balance showing panel
        self.balance_panel = QFrame(self)
        self.balance_panel.setFrameShape(QFrame.StyledPanel)
        self.balance_panel.setGeometry(22, 47, 330, 54)

        self.balance_panel_x = QHBoxLayout(self.balance_panel)
        self.balance_panel_x.setSpacing(10)

        self.current_balance_txt = QLabel("Current Balance:", self.balance_panel)

        self.balance = 0
        self.balance_txt = QLabel(f"Rs. {self.balance:,}", self.balance_panel)
        

        self.balance_panel_x.addWidget(self.current_balance_txt)
        self.balance_panel_x.addWidget(self.balance_txt)
        self.balance_panel_x.addStretch()

        self.undo_button = QPushButton(self)
        undo_icon = QIcon("undo.png")
        self.undo_button.setIcon(undo_icon)
        self.undo_button.move(500, 50)
        self.undo_button.setIconSize(QSize(24, 24))
        self.undo_button.setCursor(QCursor(link_cursor))
        self.undo_button.clicked.connect(self.undo)


        y = 142

        self.amount_label = QLabel("Amount", self)
        self.amount_label.move(28, y + 8)
        self.amount_box = QLineEdit(self)
        self.amount_box.move(83, y)
        self.amount_box.setCursor(QCursor(type_cursor))
        self.amount_box.setValidator(QIntValidator())

        self.date_label = QLabel("Date", self)
        self.date_label.move(200, y + 8)
        self.date_box = QDateEdit(self)
        self.date_box.setDisplayFormat("yyyy-MM-dd")
        self.date_box.setCalendarPopup(True)
        self.date_box.setDate(QDate.currentDate())
        self.date_box.move(234, y)
        self.date_box.setCursor(QCursor(type_cursor))

        self.time_label = QLabel("Time", self)
        self.time_label.move(370, y + 8)
        self.time_box = QLineEdit(self)
        self.time_box.setPlaceholderText("HH:mm")
        self.time_box.setInputMask("00:00;_")
        self.time_box.move(405, y)
        self.time_box.setCursor(QCursor(type_cursor))

        self.toggle_button = QPushButton("AM", self)
        self.toggle_button.setGeometry(516, 146, 33, 20)
        self.toggle_button.clicked.connect(self.toggle_between)
        self.toggle_button.setCursor(QCursor(link_cursor))



        self.paid = QRadioButton("Paid", self)
        self.paid.move(28, 185)
        self.paid.setCursor(QCursor(link_cursor))
        self.received = QRadioButton("Received", self)
        self.received.move(90, 185)
        self.received.setCursor(QCursor(link_cursor))
        self.update_radio = QRadioButton("Update", self)
        self.update_radio.move(180, 185)
        self.update_radio.setCursor(QCursor(link_cursor))


        self.description_label = QLabel("Description (optional)", self)
        self.description_label.move(28, 235)
        self.description_box = QTextEdit(self)
        self.description_box.move(28, 255)
        self.description_box.viewport().setCursor(QCursor(type_cursor))
        self.description_box.setFixedSize(521, 82)
        self.description_box.setPlaceholderText("max 50 characters")

        self.save_button = QPushButton("Save", self)
        self.save_button.clicked.connect(self.save)
        self.save_button.move(29, 348)
        self.save_button.setCursor(QCursor(link_cursor))

        self.transaction_label = QLabel("Recent Transactions:", self)
        self.transaction_label.move(28, 400)
        self.transaction_scroll = QScrollArea(self)
        self.transaction_scroll.setGeometry(21, 424, 525, 198)
        self.transaction_scroll.setWidgetResizable(True)
        self.transaction_box = QLabel(self)
        self.transaction_box.setGeometry(21, 424, 525, 198)
        #self.transaction_box.setWordWrap(True)
        self.transaction_box.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.transaction_scroll.setWidget(self.transaction_box)
        
        

        # Defining Object Names
        self.balance_panel.setObjectName("balance_panel")
        self.current_balance_txt.setObjectName("current_balance_txt")
        self.balance_txt.setObjectName("balance_txt")
        self.undo_button.setObjectName("undo_button")
        self.amount_label.setObjectName("amount_label")
        self.amount_box.setObjectName("amount_box")
        self.date_label.setObjectName("date_label")
        self.date_box.setObjectName("date_box")
        self.time_label.setObjectName("time_label")
        self.time_box.setObjectName("time_box")
        self.toggle_button.setObjectName("toggle_button")
        self.paid.setObjectName("paid")
        self.received.setObjectName("received")
        self.update_radio.setObjectName("update_radio")
        self.description_label.setObjectName("description_label")
        self.description_box.setObjectName("description_box")
        self.save_button.setObjectName("save_button")
        self.transaction_label.setObjectName("transaction_label")
        self.transaction_box.setObjectName("transaction_box")
        self.transaction_scroll.setObjectName("transaction_scroll")


        # Setting style.qss file as the style sheet of this window
        with open("style.qss", "r") as file:
            self.setStyleSheet(file.read())

        self.current_balance()
        self.update_transaction_box()


    def current_balance(self):

        amount = 0
        with open("log.txt", "r") as log:
            for line in log:

                if line.startswith("+"):
                    amount += int(line.split("Rs. ")[1].split(" ")[0].replace(",", ""))
                elif line.startswith("(-)"):
                    amount -= int(line.split("Rs. ")[1].split(" ")[0].replace(",", ""))
                elif line.startswith("[UPDATED]"):
                    amount = int(line.split("Rs. ")[1].split(" ")[0].replace(",", ""))
        
        if amount < 0:
            amount = 0

        if amount <= 9999999:
            self.balance = amount
            self.balance_txt.setText(f"Rs. {self.balance:,}")
        else:
            self.undo()
            warning = QMessageBox(self)
            warning.setWindowTitle("Maximum balance reached")
            warning.setText("Maximum balance is limited to 9,999,999")
            warning.exec_()
            return
            

    

    def undo(self):
        with open("log.txt", "r") as file:
            log = file.readlines()

        if log:
            with open("log.txt", "w") as file:
                file.writelines(log[:-1])

        self.update_transaction_box()
        self.current_balance()


    
    def update_transaction_box(self):
        with open("log.txt", "r") as file:
            log = file.readlines()

        log.reverse()

        colored_log = []

        for lines in log:
            if lines.startswith("+"):
                colored_log.append(f'<span style="color:rgb(45, 194, 45);">{lines.strip()}</span><br>')
            elif lines.startswith("(-)"):
                colored_log.append(f'<span style="color:rgb(216, 62, 62);">{lines.strip()}</span><br>')
            elif lines.startswith("[UPDATED]"):
                colored_log.append(f'<span style="color:rgb(31, 200, 230);">{lines.strip()}</span><br>')
            
        reversed_colored_log = "".join(colored_log)

        self.transaction_box.setTextFormat(Qt.RichText)
        self.transaction_box.setText(reversed_colored_log)

        

        
    def toggle_between(self):
        if self.toggle_button.text() == "AM":
            self.toggle_button.setText("PM")
        else:
            self.toggle_button.setText("AM")



    def save(self):
        if self.amount_box.text() == "":
            warning = QMessageBox(self)
            warning.setWindowTitle("Amount Required")
            warning.setText("Fill the AMOUNT field")
            warning.exec_()
            return
        
        time = ""

        time_text = self.time_box.text()
        if len(time_text) == 5:
            time = self.time_box.text().split(":")
            hour = int(time[0])
            minutes = int(time[1])
            if not(0 <= minutes <= 59 and 0 <= hour <= 24):
                time_warning = QMessageBox()
                time_warning.setWindowTitle("Time error")
                time_warning.setText("Please enter valid time")
                time_warning.exec_()
                return
            else:
                if hour > 12:
                    hour -= 12
                    self.toggle_button.setText("PM")
                elif hour == 00:
                    hour = 12
                    self.toggle_button.setText("AM")
                
                time = " at " + f"{hour:02}:{minutes:02}" + self.toggle_button.text().lower()
        
        elif len(time_text) > 1:
            time_warning = QMessageBox()
            time_warning.setWindowTitle("Time error")
            time_warning.setText("Please enter valid time")
            time_warning.exec_()
            return
         

        if not (self.paid.isChecked() or self.received.isChecked() or self.update_radio.isChecked()):
            warning = QMessageBox(self)
            warning.setWindowTitle("Selection Required")
            warning.setText("Please select either 'Paid', 'Received' or 'Update'")
            warning.exec_()
            return
        
        if len(self.description_box.text()) > 50:
            warning = QMessageBox(self)
            warning.setWindowTitle("Maximum Character Limit Reached")
            warning.setText("The description can be a maximum of 50 characters long")
            warning.exec_()
            return
        
        payment_sign = ""
        amount = "N/A"
        date = "N/A"
        description = ""

        if self.amount_box.text():
            amount = int(self.amount_box.text())
            amount = str(f"{amount:,}")
            
        if self.date_box.date().isValid():
            date = self.date_box.date().toString("yyyy-MM-dd")  

                    

        if self.paid.isChecked():
            payment_sign = "(-)"
        elif self.received.isChecked():
            payment_sign = "+"
        elif self.update_radio.isChecked():
            payment_sign = "[UPDATED]"

        if self.description_box.toPlainText():
            description = " || " + self.description_box.toPlainText()

        record = f'{payment_sign} Rs. {amount} on {date}{time}{description}\n'

        with open("log.txt", "a") as log:
            log.write(record)

        self.amount_box.clear()
        self.time_box.clear()
        self.toggle_button.setText("AM")
        self.description_box.clear()

        self.update_transaction_box()
        self.current_balance()
            
            


    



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
