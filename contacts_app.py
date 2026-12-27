from PySide6.QtWidgets import QApplication, QWidget, QFrame, QPushButton, QLabel, QLineEdit, QSpinBox
from PySide6.QtWidgets import QFormLayout, QHBoxLayout, QVBoxLayout, QMessageBox
from database import Database


class SQLBasicsSk(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setup_ui()

    def setup_ui(self):
        self.setObjectName('contactsWindow')
        self.setWindowTitle('Contacts')
        self.resize(440, 400)

        title = QLabel('Contacts')
        title.setObjectName('titleLabel')

        self.phone = QLineEdit()
        self.first_name = QLineEdit()
        self.last_name = QLineEdit()

        self.age = QSpinBox()
        self.age.setRange(0, 200)
        self.age.setButtonSymbols(QSpinBox.NoButtons)

        self.search_by_phone_button = QPushButton('Search By Phone')
        self.search_by_phone_button.setObjectName('searchButton')
        self.search_by_phone_button.clicked.connect(self.search_by_phone)

        self.add_new_button = QPushButton('Add')
        self.add_new_button.setObjectName('addButton')
        self.add_new_button.clicked.connect(self.add_new)

        self.update_button = QPushButton('Update')
        self.update_button.setObjectName('updateButton')
        self.update_button.clicked.connect(self.update_details)

        phone_row = QHBoxLayout()
        phone_row.addWidget(self.phone)
        phone_row.addWidget(self.search_by_phone_button)

        panel = QFrame()
        panel.setObjectName('formPanel')
        form = QFormLayout(panel)
        form.setContentsMargins(20, 20, 20, 20)
        form.setSpacing(14)
        form.addRow('Phone', phone_row)
        form.addRow('First Name', self.first_name)
        form.addRow('Last Name', self.last_name)
        form.addRow('Age', self.age)

        buttons_row = QHBoxLayout()
        buttons_row.addWidget(self.add_new_button)
        buttons_row.addWidget(self.update_button)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(16)
        layout.addWidget(title)
        layout.addWidget(panel)
        layout.addLayout(buttons_row)

        with open('contacts.qss') as f:
            self.setStyleSheet(f.read())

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


if __name__ == '__main__':
    app = QApplication()
    window = SQLBasicsSk()
    window.show()
    app.exec()
