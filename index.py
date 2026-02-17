from flask import Flask, render_template, g
from random import randint
from database import Database

app = Flask(__name__, static_url_path="", static_folder='static')

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        g._database = Database()
    return g._database
 
@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.disconnect()
        
@app.route('/')
def index():
   db = get_db()
   articles = db.get_articles()
   articles_shown = []
   for i in range(0,5):
      if len(articles) == 0:
         break
      index = randint(0, len(articles)-1)
      id_article = articles[index].get("id")
      articles.pop(index)
      articles_shown.append(db.get_article(id_article))
   return render_template('index.html', articles=articles_shown)
