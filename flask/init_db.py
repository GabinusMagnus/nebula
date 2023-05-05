import sqlite3

connection = sqlite3.connect('database.db')


with open('jeu.sql') as f:
    connection.executescript(f.read())

cur = connection.cursor()

cur.execute("INSERT INTO jeu (nom_joueur, score) VALUES (?, ?)",
            ('Lethargii', 156186186456102315358410)
            )

cur.execute("INSERT INTO posts (nom_joueur, score) VALUES (?, ?)",
            ('Kyky', -300)
            )

connection.commit()
connection.close()
