Django multi-user signup/login project (Doctor & Patient)

Setup:
1. python -m venv venv
2. source venv/bin/activate   (Windows: venv\Scripts\activate)
3. pip install -r requirements.txt
4. python manage.py makemigrations
5. python manage.py migrate
6. python manage.py createsuperuser  (optional)
7. python manage.py runserver

Visit:
- Signup: http://127.0.0.1:8000/signup/
- Login:  http://127.0.0.1:8000/login/

Notes:
- MEDIA files (profile pictures) are served in development automatically.
- Change SECRET_KEY in settings.py for production.
