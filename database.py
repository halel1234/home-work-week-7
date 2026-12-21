import sqlite3


class Database:
    def __init__(self, filename='Contacts.db'):
        self.con = sqlite3.connect(filename)

    def customer_exists(self, phone):
        cur = self.con.execute('SELECT id FROM Contacts WHERE phone = ?', (phone,))
        return cur.fetchone() is not None


if __name__ == "__main__":
    db = Database()
    print(db.customer_exists('051556006'))   # exists (Carmel Katsav)
    print(db.customer_exists('000000000'))   # does not exist
