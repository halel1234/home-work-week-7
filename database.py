import sqlite3


class Database:
    def __init__(self, filename='Contacts.db'):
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


if __name__ == "__main__":
    db = Database(':memory:')
    db.con.execute('''
        CREATE TABLE Contacts (
            id INTEGER PRIMARY KEY,
            first_name TEXT,
            last_name TEXT,
            phone TEXT,
            age INTEGER
        )
    ''')
    print(db.add_customer('Dana', 'Levi', '099999999'))
    print(db.add_customer('Dana', 'Levi', '099999999'))
    print(db.get_customer('099999999'))