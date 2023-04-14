# Une application minimale

> ```
> Une application Flask minimale ressemble à quelque chose comme ceci :
>
> from flask import Flask
>
> app = Flask(__name__)
>
> @app.route("/")
> def hello_world():
>     return "<p>Hello, World!</p>"
> Alors, que fait ce code ?
>
> D’abord nous avons importé la classe Flask. Une instance de cette classe sera notre application WSGI.
>
> Ensuite, nous créons une instance de cette classe. Le premier argument est le nom du module ou du paquet de l’application. __name__ est un raccourci pratique qui est approprié pour la plupart des cas. Ceci est nécessaire pour que Flask sache où chercher les ressources telles que les modèles et les fichiers statiques.
>
> Nous utilisons ensuite le décorateur route() pour indiquer à Flask quelle URL doit déclencher notre fonction.
>
> Cette fonction renvoie le message que nous voulons afficher dans le navigateur de l’utilisateur. Le type de contenu par défaut est du HTML, donc le HTML dans la chaîne de caractères sera rendu par le navigateur.
>
> Enregistrez-le sous le nom de hello.py ou quelque chose de similaire. Veillez à ne pas appeler votre application flask.py car cela entrerait en conflit avec Flask lui-même.
> ```
