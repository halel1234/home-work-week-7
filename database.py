import sqlite3


class Database:
    def __init__(self, filename='Contacts.db'):
        self.con = sqlite3.connect(filename)


if __name__ == "__main__":
    db = Database()
    rows = db.con.execute('SELECT * FROM Contacts').fetchall()
    print(rows)
