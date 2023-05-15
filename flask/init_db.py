import sqlite3

connection = sqlite3.connect('database.db')


with open('jeu.sql') as f:
    connection.executescript(f.read())


cur = connection.cursor()

cur.execute("INSERT INTO jeu (nom_et_score) VALUES (?)",
            ('Lulu 153752')
            )

cur.execute("INSERT INTO jeu (nom_et_score) VALUES (?)",
            ('KyLS 15641')
            )

connection.commit()
connection.close()
