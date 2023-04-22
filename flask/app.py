from flask import Flask

app = Flask(__name__)

@app.route('/hello/<name>')
def hello(name):
    return render_template('test.html', name=name)