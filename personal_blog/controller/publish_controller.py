from flask import Response,url_for
from db import db
def publish(title,date,content):

    #connect to db
    try:
        conn = db.get_connection()
    except Exception as e:
        print("Failled to connect with db")

    # write
    try:
        conn.execute(
        "INSERT INTO articles (title,date,content) VALUES (?,?,?)",
        (title,date,content))
        conn.commit()
        # it is mandatory to return a response
        return Response(
                    f"<script>alert('Created Article!'); window.location.href='{url_for('admin_page')}';</script>",
                )
    except Exception as e:
        return Response(
            f"<script>alert('Failed to write to database! {e}');</script>",
        )
    finally:
        conn.close()


