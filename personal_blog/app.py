from flask import Flask,Response
from flask import render_template
from flask import request,session
from controller.home_controller import render_home
from controller.publish_controller import publish
from controller.find_article_controller import find_article
from controller.admin_controller import list_articles,edit_article,show_edit_page,delete,login


app = Flask(__name__)
#for session to work
app.secret_key = "SUPER_SECRET_KEY"
@app.route("/home")
def  home():
    return render_home()

#get to display and post to pass data
@app.route("/new",methods=['GET','POST'])
def new_article():
    if request.method == 'POST':
        title = request.form.get("title")
        date = request.form.get("date")
        content = request.form.get("content")
        return publish(title,date,content)
    else:
        return render_template("new.html")

@app.route("/article/<int:article_id>")
def  show_article(article_id):
    return find_article(article_id)

@app.route("/admin")
def  admin_page():
    if "username" in session:
        return list_articles()
    else :
        return Response(
    "<script>alert('Not logged in');</script>",
    content_type="text/html" # was not showing pop us without this
)


@app.route("/edit/<int:article_id>",methods = ['GET','POST'])
def  edit_page(article_id):
    title = request.form.get("title")
    date = request.form.get("date")
    content = request.form.get("content")
    if request.method == 'GET':
        return show_edit_page(article_id)
    else:
        return edit_article(article_id,title,date,content)


@app.route("/delete<int:article_id>")
def  delete_article(article_id):
    return delete(article_id=article_id)

@app.route("/login",methods=['GET','POST'])
def login_page():
    username = request.form.get("username")
    password = request.form.get("password")

    if request.method == 'GET':
        return render_template("login.html")
    else:
        return login(username,password)
