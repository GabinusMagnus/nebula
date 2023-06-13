import sqlite3

connection = sqlite3.connect('database.db')


with open('jeu.sql') as f:
    connection.executescript(f.read())


cur = connection.cursor()

score_tintin = cur.execute("SELECT score FROM jeu WHERE nom = 'Kyky';")
score_tintin_nouveau = 12

cur.execute("INSERT INTO jeu (nom, score) VALUES ('Lulu', 156316)")
cur.execute("INSERT INTO jeu (nom, score) VALUES ('Kyky', 18)")
cur.execute(f"INSERT INTO jeu (nom, score) VALUES ('Tintin', {score_tintin_nouveau} + {score_tintin})")


connection.commit()
connection.close()