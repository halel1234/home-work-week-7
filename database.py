import sqlite3


class Database:
    def __init__(self, filename='contacts.db'):
        self.con = sqlite3.connect(filename)

    def customer_exists(self, phone):
        cur = self.con.execute('SELECT id FROM Contacts WHERE phone = ?', (phone,))
        return cur.fetchone() is not None

    def get_customer(self, phone):
        cur = self.con.execute(
            'SELECT first_name, last_name, phone, age FROM Contacts WHERE phone = ?',
            (phone,))
        return cur.fetchone()

    def add_customer(self, first_name, last_name, phone, age=None):
        if self.customer_exists(phone):
            return False
        with self.con:
            self.con.execute(
                'INSERT INTO Contacts (first_name, last_name, phone, age) VALUES (?, ?, ?, ?)',
                (first_name, last_name, phone, age))
        return True

    def update_customer(self, phone, first_name, last_name, age=None):
        if not self.customer_exists(phone):
            return False
        with self.con:
            self.con.execute(
                'UPDATE Contacts SET first_name = ?, last_name = ?, age = ? WHERE phone = ?',
                (first_name, last_name, age, phone))
        return True