# CyberShield

A small Flask web app for cybersecurity awareness training. Content is split into
lessons, each lesson has multiple chapters, and every lesson has its own quiz.
The interface uses a dark security-operations theme with glass panels, neon
accents, live-style terminal details and progress indicators.

## Run locally

```powershell
cd "$env:USERPROFILE\Downloads\CyberShield\CyberShield"
python -m pip install -r requirements.txt
python app.py
```

Then open <http://127.0.0.1:5000>.

## What's in this repository

| File | Purpose |
| --- | --- |
| `app.py` | Flask backend: routes, auth, lesson/quiz logic, admin panel |
| `templates/` | HTML/Jinja2 pages (shared dark security-ops theme) |
| `static/css/style.css`, `static/js/script.js` | Frontend styling and scripts |
| `cybershield.db` | SQLite database with seeded demo content |
| `CyberShield_10_Slide_Pitch_Deck.pptx` | Final 10-slide EDP pitch deck (use this one) |
| `CyberShield_EDP_Pitch_Deck.pptx` | Longer 14-slide EDP version |
| `CyberShield_Demo.mp4` | ~40-second recorded walkthrough of the working app |
| `generate_pitch_deck*.py` | Scripts that regenerate the PowerPoint files |

## Structure

- **Lessons** — four topics: Introduction, Phishing, Passwords, Malware.
- **Chapters** — three chapters per lesson, stored in the `chapters` table.
- **Lesson quizzes** — three questions per lesson, linked by `quiz_results.lesson_id`.
- **Dashboard** — shows progress separately for each lesson.

Routes:

| Route | Purpose |
| --- | --- |
| `/lessons` | List lessons with chapter and question counts |
| `/lesson/<id>` | Lesson overview with its chapter list |
| `/lesson/<id>/chapter/<id>` | Read one chapter, with previous/next navigation |
| `/quizzes` | Choose a lesson quiz |
| `/quiz/<id>` | Take that lesson's quiz |
| `/admin` | Manage lessons, chapters, questions and review results |

`/quiz` redirects to `/quizzes` for compatibility with the old single-quiz link.

## Optional environment variables

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Signs Flask session cookies. Set this in production; otherwise a random key is generated on each start. |
| `ADMIN_PASSWORD` | Password used when the admin account is first created. Defaults to `Admin@123` for the demo. |
| `FLASK_DEBUG` | Set to `1` to enable the debugger. Off by default. |

Example:

```powershell
$env:SECRET_KEY = "a-long-random-string"
$env:ADMIN_PASSWORD = "ChooseAStrongPassword"
$env:FLASK_DEBUG = "0"
python app.py
```

If the database already contains the admin account, changing `ADMIN_PASSWORD`
will not update it. Delete `cybershield.db` and restart to recreate everything,
or update the stored hash from the project folder:

```powershell
@'
from werkzeug.security import generate_password_hash
import sqlite3
conn = sqlite3.connect("cybershield.db")
conn.execute(
    "UPDATE users SET password_hash = ? WHERE email = ?",
    (generate_password_hash("ChooseAStrongPassword"), "admin@cybershield.com"),
)
conn.commit()
conn.close()
'@ | python -
```

## Database migration

Starting the app upgrades an older `cybershield.db` automatically:

- adds `lesson_id` to `quiz_questions` and `quiz_results`;
- creates the `chapters` table;
- links existing seeded questions to their lesson;
- adds the missing lesson-specific questions;
- leaves old overall quiz attempts marked as `General (legacy)`.

A backup of the pre-migration database was saved next to the project folder.

## Security notes

- All POST forms include a CSRF token.
- Passwords are hashed with Werkzeug and must be at least 8 characters.
- Debug mode is disabled unless `FLASK_DEBUG=1` is set.
- The CAPTCHA is a simple text CAPTCHA intended for a classroom demo, not production.
