from flask import Response,url_for
from flask import render_template,abort,session,redirect
from db import db

def list_articles():

    #connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

    # write
    try:
        articles = conn.execute(
            "SELECT * FROM articles"
        ).fetchall()

        if articles is None:
            abort(404)
        return render_template("admin.html",articles=articles)
    
    except Exception as e:
        return Response(
            f"<script>alert('Failed to read from  database! {e}');</script>",
        )
    finally:
        conn.close()

def show_edit_page(article_id):
#connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

    # write
    try:
        article = conn.execute(
            "SELECT * FROM articles WHERE id = ?",
            (article_id,) #execute needs a ist or tuple so ',' is needed
        ).fetchone()

        if article is None:
            abort(404)

        return render_template("edit.html",article=article)
    except Exception as e:
        return Response(
            f"<script>alert('Failed to read from  database! {e}');</script>",
        )

def edit_article(article_id,title,date,content):

 #connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

#update article
    try:

        conn.execute(
            "UPDATE articles SET title = ?, date = ?, content = ? WHERE id = ?",
            (title,date,content,article_id))
        conn.commit()
        return Response(
                    f"<script>alert('Updated Article!'); window.location.href = '{url_for('admin_page')}';</script>",
                )
    except Exception as e:
        return Response(
            f"<script>alert('Failed to update database! {e}');</script>",
        )
    finally:
        conn.close()

def delete(article_id):
#connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

#update article
    try:

        conn.execute(
            "DELETE FROM articles WHERE id = ?", (article_id,)
        )
        conn.commit()
        return Response(
                    f"<script>alert('Deleted Article!'); window.location.href = '{url_for('admin_page')}';</script>",
                )
    except Exception as e:
        return Response(
            f"<script>alert('Failed to delete article from database! {e}');</script>",
        )
    finally:
        conn.close()

def login(username,password):

    #connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

    # write
    try:
        user = conn.execute(
            "SELECT username FROM users WHERE username = ? AND password = ?",
            (username,password) #execute needs a kist or tuple so , is needed
        ).fetchone()

        if user is None:
            logged_in = False
            f"<script>alert(Invalid credentials);</script>",
        else:
            logged_in = True
            session["username"] = username
            print(user["username"])
            print(logged_in)
            print(session["username"])
        
            return redirect(url_for('admin_page'))
        
    except Exception as e:
        return Response(
            f"<script>alert('Failed fetch users from database! {e}');</script>",
        )
    finally:
        conn.close()