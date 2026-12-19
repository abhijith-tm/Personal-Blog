from flask import Flask
from flask import render_template

app = Flask(__name__)



@app.route("/home")
def  edit_article():
    return render_template("home.html")

@app.route("/new")
def new_article(name="Abhi"):
    return render_template("new.html",person=name)

@app.route("/edit")
def  edit_article():
    return render_template("edit.html")

@app.route("/admin")
def  edit_article():
    return render_template("admin.html")


@app.route("/article")
def  edit_article():
    return render_template("edit.html")