import sqlite3


class Database:
    def __init__(self, filename='Contacts.db'):
        self.con = sqlite3.connect(filename)

    def customer_exists(self, phone):
        cur = self.con.execute('SELECT id FROM Contacts WHERE phone = ?', (phone,))
        return cur.fetchone() is not None

    def get_customer(self, phone):
        cur = self.con.execute(
            'SELECT first_name, last_name, phone, age FROM Contacts WHERE phone = ?', (phone,))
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
    db = Database()
    print(db.customer_exists('051556006'))   # exists
    print(db.customer_exists('000000000'))   # does not exist
    print(db.get_customer('051556006'))      # the details
    print(db.get_customer('000000000'))      # None
    print(db.add_customer('Test', 'User', '099999999'))      # True - added, without age
    print(db.add_customer('Test', 'User', '099999999', 30))  # False - already exists
    print(db.get_customer('099999999'))                      # the new customer