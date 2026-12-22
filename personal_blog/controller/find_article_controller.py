from flask import Response
from flask import render_template,abort
from db import db

def find_article(article_id):

    #connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

    # write
    try:
        print(type(article_id))
        article = conn.execute(
            "SELECT * FROM articles WHERE id = ?",
            (article_id,) #execute needs a kist or tuple so , is needed
        ).fetchone()

        if article is None:
            abort(404)
        print(article["title"])
        return render_template("article.html",article=article)
    
    except Exception as e:
        return Response(
            f"<script>alert('Failed to read from  database! {e}');</script>",
        )
    finally:
        conn.close()


