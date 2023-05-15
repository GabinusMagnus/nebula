import sqlite3
from flask import Flask, render_template
app = Flask(__name__, template_folder='templates')


@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    curseur = conn.cursor()
    curseur.execute('SELECT * FROM database')
    scores = curseur.fetchall()
    return render_template('index.html', scores=scores)