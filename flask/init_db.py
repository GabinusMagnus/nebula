import sqlite3

connection = sqlite3.connect('database.db')


with open('jeu.sql') as f:
    connection.executescript(f.read())

cur = connection.cursor()

cur.execute("INSERT INTO jeu (nom_joueur, score) VALUES (?, ?)",
            ('Lethargii', 152)
            )

cur.execute("INSERT INTO jeu (nom_joueur, score) VALUES (?, ?)",
            ('Kyky', 15)
            )

connection.commit()
connection.close()
