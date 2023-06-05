import sqlite3

connection = sqlite3.connect('database.db')


with open('jeu.sql') as f:
    connection.executescript(f.read())


cur = connection.cursor()

cur.execute("INSERT INTO jeu (nom, argent) VALUES ('Lulu', 156316)")
cur.execute("INSERT INTO jeu (nom, argent) VALUES ('Kyky', 18619)")

connection.commit()
connection.close()
