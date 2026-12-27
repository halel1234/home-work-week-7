from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QSpinBox, QDoubleSpinBox, QTextEdit, QSlider
from PySide6.QtWidgets import QMessageBox
from database import Database


class SQLBasicsSk(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle('SQL Basics')
        self.setGeometry(851, 200, 358, 283)

        self.first_name = QLineEdit('', self)
        self.first_name.setGeometry(110, 20, 100, 30)

        self.first_name_label = QLabel('First Name', self)
        self.first_name_label.setGeometry(10, 20, 99, 30)

        self.last_name = QLineEdit('', self)
        self.last_name.setGeometry(110, 70, 100, 30)

        self.phone = QLineEdit('', self)
        self.phone.setGeometry(110, 120, 100, 30)

        self.age = QSpinBox(self)
        self.age.setGeometry(110, 170, 100, 30)
        self.age.setMinimum(0)
        self.age.setMaximum(200)
        self.age.setValue(0)

        self.last_name_label = QLabel('Last Name', self)
        self.last_name_label.setGeometry(10, 70, 100, 30)

        self.phone_label = QLabel('Phone', self)
        self.phone_label.setGeometry(10, 120, 100, 30)

        self.age_label = QLabel('Age', self)
        self.age_label.setGeometry(10, 170, 100, 30)

        self.search_by_phone_button = QPushButton('Search By Phone', self)
        self.search_by_phone_button.setGeometry(220, 120, 120, 30)
        self.search_by_phone_button.setCheckable(False)
        self.search_by_phone_button.clicked.connect(self.search_by_phone)

        self.add_new_button = QPushButton('Add', self)
        self.add_new_button.setGeometry(10, 240, 100, 30)
        self.add_new_button.setCheckable(False)
        self.add_new_button.clicked.connect(self.add_new)

        self.update_button = QPushButton('Update', self)
        self.update_button.setGeometry(130, 240, 100, 30)
        self.update_button.setCheckable(False)
        self.update_button.clicked.connect(self.update_details)


    def search_by_phone(self):
        customer = self.db.get_customer(self.phone.text())
        if customer is None:
            QMessageBox.warning(self, 'Search', 'Customer not found')
            return
        first_name, last_name, phone, age = customer
        self.first_name.setText(first_name)
        self.last_name.setText(last_name)
        if age is None:
            age = 0
        self.age.setValue(age)

    def add_new(self):
        age = self.age.value()
        if age == 0:
            age = None
        added = self.db.add_customer(
            self.first_name.text(), self.last_name.text(), self.phone.text(), age)
        if added:
            QMessageBox.information(self, 'Add', 'Customer added')
        else:
            QMessageBox.warning(self, 'Add', 'Phone already exists')

    def update_details(self):
        age = self.age.value()
        if age == 0:
            age = None
        updated = self.db.update_customer(
            self.phone.text(), self.first_name.text(), self.last_name.text(), age)
        if updated:
            QMessageBox.information(self, 'Update', 'Customer updated')
        else:
            QMessageBox.warning(self, 'Update', 'Customer not found')

    
