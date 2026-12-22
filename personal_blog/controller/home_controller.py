from flask import Response
from flask import render_template
from db import db
def render_home():

    #connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

    try:
        articles =  conn.execute(
            "SELECT * FROM articles").fetchall()
        return render_template("home.html",articles=articles)
    except Exception as e:
        return Response(
            f"<script>alert('Failed to read from database! {e}');</script>",
        )
    finally:
        conn.close()


