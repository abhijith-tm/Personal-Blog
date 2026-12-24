# Personal Blog

A simple personal blog built with **Flask** and **SQLite**.

## Features
- View all articles and individual article pages
- Admin login with session support
- Create, edit, and delete articles

## Run

```bash
pip install flask
cd personal_blog
flask run
```

Open `http://127.0.0.1:5000/home` in your browser.

## Routes
- `/home` — List all articles
- `/article/<id>` — View an article
- `/login` — Admin login
- `/admin` — Admin dashboard (requires login)
- `/new` — Create a new article
- `/edit/<id>` — Edit an article
- `/delete<id>` — Delete an article
