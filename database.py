import sqlite3

def _build_article(result_set_item):
    article = {}
    article["id"] = result_set_item[0]
    article["title"] = result_set_item[1]
    article["content"] = result_set_item[2]
    article["author"] = result_set_item[3]
    article["date"] = result_set_item[4]
    
    return article

class Database:
    def __init__(self):
        self.connection = None

    def get_connection(self):
        if self.connection is None:
            self.connection = sqlite3.connect('db/articles.db')
        return self.connection

    def disconnect(self):
        if self.connection is not None:
            self.connection.close()
            
    def get_articles(self):
        cursor = self.get_connection().cursor()
        query = ("select id, title, content, author, date from articles")
        cursor.execute(query)
        all_data = cursor.fetchall()
        return [_build_article(item) for item in all_data]
    
    def get_article(self, article_id):
        cursor = self.get_connection().cursor()
        query = ("select id, title, content, author, date from articles where id = ?")
        cursor.execute(query, (article_id,))
        item = cursor.fetchone()
        if item is None:
            return item
        else:
            return _build_article(item)
        
    def add_article(self, title, content, author, date):
        connection = self.get_connection()
        query = ("insert into articles(title, content, author, date) values(?, ?, ?, ?)")
        connection.execute(query, (title, content, author, date))
        cursor = connection.cursor()
        cursor.execute("select last_insert_rowid()")
        last_id = cursor.fetchone()[0]
        connection.commit() # commit changes 
        return last_id
    
    def search_articles(self, query):
        cursor = self.get_connection().cursor()
        q = f"%{query.lower()}%"
        cursor.execute("select id, title, content, author, date from articles where lower(title) like ? or lower(content) like ?", (q, q))
        all_data = cursor.fetchall()
        return [_build_article(item) for item in all_data]

    