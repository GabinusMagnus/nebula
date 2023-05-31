import sqlite3
from flask import Flask, render_template
app = Flask(__name__, template_folder='templates')


@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    curseur = conn.cursor()
    
    # lemeilleur doit être un type natif
    lemeilleur = ''
    for i in curseur.execute('SELECT nom, max(score) FROM jeu'):
        lemeilleur += f"{i}"
    return render_template('index.html', meilleur_joueur = lemeilleur)

@app.route('/table')
def renvoie_table():
    conn = sqlite3.connect('database.db')
    curseur = conn.cursor()
    
    table_str = ''
    for i in curseur.execute('SELECT * FROM jeu'):
        table_str += f"{i}"
    return render_template('table.html', tableau = table_str)
