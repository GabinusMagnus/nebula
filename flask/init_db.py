import sqlite3

connection = sqlite3.connect('database.db')


with open('jeu.sql') as f:
    connection.executescript(f.read())


cur = connection.cursor()

cur.execute("INSERT INTO jeu (nom, score) VALUES ('Lulu', 156316)")
#cur.execute("INSERT INTO jeu (nom, score) VALUES (?, ?)",
#            (Lulu)
#            )

cur.execute("INSERT INTO jeu (nom, score) VALUES ('Kyky', 18619)")

connection.commit()
connection.close()
