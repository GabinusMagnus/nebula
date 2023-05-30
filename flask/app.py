import sqlite3
from flask import Flask, render_template
app = Flask(__name__, template_folder='templates')


@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    curseur = conn.cursor()
    
    # Expérimental
    scores = []
    for i in range curseur.execute('SELECT * FROM database'):
        scores.append(i[0])
        scores.append(i[1])
    return render_template('index.html', scores=scores)