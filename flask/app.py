from flask import Flask, render_template

app = Flask(__name__)


@app.route('/home/gabin/git/test_serveur/flask/')
def index():
    return render_template('index.html')
