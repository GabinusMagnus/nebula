import sqlite3
from flask import Flask, render_template, redirect, url_for, request
app = Flask(__name__, template_folder='templates')


@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    curseur = conn.cursor()
    
    # lemeilleur doit être un type natif
    lemeilleur = ''
    for i in curseur.execute('SELECT nom, max(argent) FROM jeu'):
        lemeilleur += f"{i}"
    return render_template('index.html', meilleur_joueur = lemeilleur)

@app.route('/table')
def renvoie_table():
    conn = sqlite3.connect('database.db')
    curseur = conn.cursor()
    
    table = []
    for i in curseur.execute('SELECT * FROM jeu'):
        table.append(i)
    return render_template('table.html', tableau = table)

@app.route('/connexion')
def connexion():
    if request.method == 'POST':
        nom_joueur = request.form['nom']
        global nom_joueur
    
    return render_template('connexion.html')

@app.route('/casino')
def casino():
    casino_roulette = 