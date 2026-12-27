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


if __name__ == "__main__":
    db = Database()
    print(db.get_customer('051556006'))
    print(db.get_customer('000000000'))