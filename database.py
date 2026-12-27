import sqlite3


class Database:
    def __init__(self, filename='Contacts.db'):
        self.con = sqlite3.connect(filename)


if __name__ == "__main__":
    db = Database()
    cur = db.con.execute('SELECT COUNT(*) FROM Contacts')
    print(cur.fetchone()[0])