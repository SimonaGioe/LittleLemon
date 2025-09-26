How to run
----------

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

MySQL: (if needed) configured in settings.py; project currently runs with SQLite for convenience.

API paths to test in Insomnia
-----------------------------

GET /api/menu            (menu list)
GET /api/menu/<id>/      (menu item detail)
GET /api/bookings/       (list)
POST /api/bookings/      (create; requires Basic Auth)
POST /api/registration/  (create user)


Auth
----

Use Basic Auth with a user created via /api/registration/ or Django admin.
