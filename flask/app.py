import sqlite3

# pour la roulette
import random
from jeux_nebula import casino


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
        global nom_joueur
        nom_joueur = request.form['nom']
        return redirect(url_for('connexion_reussie'))
    
    return render_template('connexion.html')

@app.route('/connexion_reussie')
def confirmation():
    return 'connexion réussie ! Bienvenue, ', nom_joueur


@app.route('/casino')
def casino():
    casino_roulette = casino()
    return casino_roulette.jouer()

@app.route('/roulette')
def roulette():
    conn = sqlite3.connect('database.db')
    curseur = conn.cursor()
    
    roulette_de_la_chance = casino()
    curseur.execute(f"INSERT INTO jeu (score) VALUES ({score_joueur})")
    return roulette.jouer()
