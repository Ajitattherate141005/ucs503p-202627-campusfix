# CampusFix — UCS503 Software Engineering
Local academic prototype for campus complaints. Python Flask, SQLite, Jinja HTML and CSS.

## Windows quick start
1. Install Python 3.10+ from python.org (select Add Python to PATH).
2. Extract this folder. Double-click START_WINDOWS.bat, or open CMD in the folder and run `py -m pip install -r requirements.txt` then `py app.py`.
3. Open http://127.0.0.1:5000 in your browser. Keep the terminal open.

## Demo
Student: student@campusfix.demo / Student123!
Admin: admin@campusfix.demo / Admin123!
Submit a complaint as student, sign out, sign in as admin and change status, then sign in as student to verify. SQLite stores changes across restarts. No real campus integration or email delivery. Demo accounts are public defaults; do not deploy publicly without removing them and configuring a persistent SECRET_KEY and production server.

## Files
app.py: routing, database and permissions; templates/: pages; static/: styling; requirements.txt: dependencies. The database is created on first launch. Delete campusfix.db with the server stopped to reset all records.
