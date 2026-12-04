import sqlite3
import random
import secrets
import string
import os
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    abort
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


app = Flask(__name__)

# In production, set SECRET_KEY in the environment so sessions survive restarts.
# The random fallback avoids shipping a publicly known signing key.
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

DATABASE = "cybershield.db"


# ================= SEEDED CONTENT =================

LESSON_SEEDS = [

    (
        "Introduction to Cybersecurity",
        "Cybersecurity protects computers, networks, applications and data from "
        "unauthorized access, damage or theft.\n"
        "It combines technology, processes and people working together to reduce risk."
    ),

    (
        "Phishing Awareness",
        "Phishing is a social engineering attack that uses fake messages or "
        "websites to steal information.\n"
        "Learning to spot the warning signs helps you avoid giving attackers "
        "your credentials or money."
    ),

    (
        "Password Security",
        "Passwords are still the most common way to protect accounts.\n"
        "Strong, unique passwords and multi-factor authentication make "
        "unauthorized access much harder."
    ),

    (
        "Malware Awareness",
        "Malware is software designed to damage systems, steal information or "
        "disrupt operations.\n"
        "Safe browsing, updates and backups are the foundations of good "
        "malware defence."
    )

]


CHAPTER_SEEDS = {

    "Introduction to Cybersecurity": [
        (
            "What Cybersecurity Means",
            "Cybersecurity is the practice of protecting systems, networks, "
            "applications and data from unauthorized access, damage or theft.\n"
            "It is not only a technology problem. Technical controls such as "
            "encryption and firewalls work best when people also follow safe "
            "habits.\n"
            "The goal is not perfect security, but reducing risk to an "
            "acceptable level."
        ),
        (
            "The CIA Triad",
            "Confidentiality means information is available only to authorized "
            "people.\n"
            "Integrity means data is accurate and has not been changed without "
            "permission.\n"
            "Availability means systems and data are usable when legitimate "
            "users need them.\n"
            "Most security controls protect one or more of these three properties."
        ),
        (
            "Common Everyday Threats",
            "Malware is software built to harm or exploit a device.\n"
            "Phishing uses deceptive messages to trick people into revealing "
            "information.\n"
            "Social engineering manipulates trust rather than exploiting code.\n"
            "Weak passwords, unpatched software and careless sharing cause many "
            "real-world incidents."
        )
    ],

    "Phishing Awareness": [
        (
            "How Phishing Works",
            "An attacker impersonates a trusted organization such as a bank, "
            "delivery company or internal IT department.\n"
            "The message creates urgency, asks you to act quickly and links to "
            "a fake website that looks convincing.\n"
            "Once you enter credentials or payment details, the attacker "
            "captures them."
        ),
        (
            "Warning Signs to Recognize",
            "Check the sender address, not just the display name. A mismatched "
            "domain is a common clue.\n"
            "Be cautious of generic greetings, spelling mistakes, unexpected "
            "attachments and threats of immediate consequences.\n"
            "Hover over links before clicking. A link's visible text can differ "
            "from its real destination."
        ),
        (
            "How to Respond Safely",
            "Do not click links or open attachments in suspicious messages.\n"
            "Verify the request through an official channel, such as typing the "
            "website address yourself or calling the organization.\n"
            "Report the message, and if you already entered credentials, change "
            "your password immediately and enable multi-factor authentication."
        )
    ],

    "Password Security": [
        (
            "Why Passwords Fail",
            "Short, predictable or reused passwords are easy to guess or crack.\n"
            "Reusing one password means a breach on one site can unlock accounts "
            "elsewhere.\n"
            "Passwords also leak through phishing, shoulder surfing and malware."
        ),
        (
            "Building Strong Passwords",
            "Use long passwords of at least 12 characters. A passphrase made of "
            "several unusual words is both strong and memorable.\n"
            "Use a different password for every account. A password manager can "
            "generate and store them safely.\n"
            "Avoid names, birthdays, common words and simple substitutions such "
            "as replacing 'o' with '0'."
        ),
        (
            "Extra Layers of Protection",
            "Enable multi-factor authentication wherever possible. Even a stolen "
            "password is far less useful without the second factor.\n"
            "Never share one-time codes or approve login prompts you did not "
            "start.\n"
            "Change a password as soon as you suspect exposure, and keep recovery "
            "email addresses and phone numbers up to date."
        )
    ],

    "Malware Awareness": [
        (
            "Types of Malware",
            "Viruses attach themselves to files and spread when those files are "
            "opened.\n"
            "Worms spread across networks without user action.\n"
            "Trojans disguise themselves as legitimate software.\n"
            "Ransomware encrypts files and demands payment, while spyware quietly "
            "collects information."
        ),
        (
            "How Infections Happen",
            "Malware arrives through infected email attachments, malicious "
            "downloads and fake software updates.\n"
            "Compromised websites, unsafe USB drives and pirated software are "
            "other common sources.\n"
            "Keeping software patched closes the vulnerabilities many attacks "
            "rely on."
        ),
        (
            "Prevention and Response",
            "Install updates, use reputable security software and download only "
            "from trusted sources.\n"
            "Keep regular backups so a ransomware incident does not force you to "
            "consider paying.\n"
            "If a device is infected, disconnect it from the network, remove the "
            "malware, change important passwords and restore clean backups."
        )
    ]

}


QUESTION_SEEDS = {

    "Introduction to Cybersecurity": [
        (
            "What does cybersecurity protect?",
            "Only computers",
            "Only mobile phones",
            "Computers, networks and data",
            "Only websites",
            "C"
        ),
        (
            "Why are software updates important?",
            "They can fix security vulnerabilities",
            "They remove all files",
            "They disable passwords",
            "They reduce security",
            "A"
        ),
        (
            "What is encryption?",
            "Converting data into a protected format",
            "Deleting all data",
            "Removing antivirus",
            "Increasing internet speed",
            "A"
        )
    ],

    "Phishing Awareness": [
        (
            "What is phishing?",
            "A type of cyber attack",
            "A network cable",
            "A hardware upgrade",
            "A database",
            "A"
        ),
        (
            "What is social engineering?",
            "Manipulating people to reveal information",
            "A network cable",
            "A type of database",
            "A hardware upgrade",
            "A"
        ),
        (
            "What should you do with a suspicious email?",
            "Report it and avoid clicking its links",
            "Forward it to all your friends",
            "Open the attachment to check it",
            "Reply with your password",
            "A"
        )
    ],

    "Password Security": [
        (
            "What is a brute-force attack?",
            "Trying many possible passwords",
            "Installing updates",
            "Creating backups",
            "Encrypting a backup",
            "A"
        ),
        (
            "Which practice improves account security?",
            "Using unique passwords",
            "Sharing OTPs",
            "Using the same password everywhere",
            "Disabling MFA",
            "A"
        ),
        (
            "What should you do if your password is exposed?",
            "Ignore it",
            "Change it and review account security",
            "Share it again",
            "Post it online",
            "B"
        )
    ],

    "Malware Awareness": [
        (
            "What is a data backup?",
            "A copy of important data",
            "A computer virus",
            "A phishing email",
            "A network cable",
            "A"
        ),
        (
            "What is ransomware?",
            "Malware that encrypts files and demands payment",
            "A free antivirus tool",
            "A type of password manager",
            "A safe browsing habit",
            "A"
        ),
        (
            "Which habit most reduces malware risk?",
            "Keeping software updated and avoiding untrusted downloads",
            "Disabling all security warnings",
            "Opening every email attachment",
            "Using the same password everywhere",
            "A"
        )
    ]

}


# ================= DATABASE CONNECTION =================

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# ================= DATABASE HELPERS =================

def ensure_column(connection, table, column, definition):

    columns = {
        row["name"]
        for row in connection.execute(f"PRAGMA table_info({table})")
    }

    if column not in columns:
        connection.execute(
            f"ALTER TABLE {table} ADD COLUMN {column} {definition}"
        )


def lesson_id_for_title(connection, title):

    row = connection.execute(
        "SELECT id FROM lessons WHERE title = ?",
        (title,)
    ).fetchone()

    return row["id"] if row else None


def get_lesson_progress(connection, user_id):

    return connection.execute("""
        SELECT
            l.id,
            l.title,
            l.content,
            (
                SELECT COUNT(*)
                FROM chapters c
                WHERE c.lesson_id = l.id
            ) AS chapter_count,
            (
                SELECT COUNT(*)
                FROM quiz_questions q
                WHERE q.lesson_id = l.id
            ) AS question_count,
            (
                SELECT r.score
                FROM quiz_results r
                WHERE r.user_id = ? AND r.lesson_id = l.id
                ORDER BY r.id DESC
                LIMIT 1
            ) AS latest_score,
            (
                SELECT r.total
                FROM quiz_results r
                WHERE r.user_id = ? AND r.lesson_id = l.id
                ORDER BY r.id DESC
                LIMIT 1
            ) AS latest_total
        FROM lessons l
        ORDER BY l.id
    """, (user_id, user_id)).fetchall()


# ================= INITIALIZE DATABASE =================

def init_db():

    connection = get_db()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chapters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lesson_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            position INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE CASCADE
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS quiz_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lesson_id INTEGER,
            question TEXT NOT NULL,
            option_a TEXT NOT NULL,
            option_b TEXT NOT NULL,
            option_c TEXT NOT NULL,
            option_d TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE CASCADE
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lesson_id INTEGER,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE CASCADE
        )
    """)

    # Migrate databases created before lesson-specific quizzes existed.
    ensure_column(connection, "quiz_questions", "lesson_id", "INTEGER")
    ensure_column(connection, "quiz_results", "lesson_id", "INTEGER")

    # ================= LESSONS =================

    lesson_count = connection.execute(
        "SELECT COUNT(*) FROM lessons"
    ).fetchone()[0]

    if lesson_count == 0:
        connection.executemany(
            "INSERT INTO lessons (title, content) VALUES (?, ?)",
            LESSON_SEEDS
        )

    # ================= CHAPTERS =================

    chapter_count = connection.execute(
        "SELECT COUNT(*) FROM chapters"
    ).fetchone()[0]

    if chapter_count == 0:

        for title, chapters in CHAPTER_SEEDS.items():

            lesson_id = lesson_id_for_title(connection, title)

            if lesson_id is None:
                continue

            for position, (chapter_title, chapter_content) in enumerate(
                chapters,
                start=1
            ):

                connection.execute("""
                    INSERT INTO chapters
                    (lesson_id, title, content, position)
                    VALUES (?, ?, ?, ?)
                """, (
                    lesson_id,
                    chapter_title,
                    chapter_content,
                    position
                ))

    # ================= LESSON-SPECIFIC QUESTIONS =================

    # This is idempotent: existing questions are linked to their lesson and
    # missing seeded questions are added without creating duplicates.
    for title, questions in QUESTION_SEEDS.items():

        lesson_id = lesson_id_for_title(connection, title)

        if lesson_id is None:
            continue

        for question, option_a, option_b, option_c, option_d, correct in questions:

            existing = connection.execute(
                "SELECT id FROM quiz_questions WHERE question = ?",
                (question,)
            ).fetchone()

            if existing is None:

                connection.execute("""
                    INSERT INTO quiz_questions
                    (
                        lesson_id,
                        question,
                        option_a,
                        option_b,
                        option_c,
                        option_d,
                        correct_answer
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    lesson_id,
                    question,
                    option_a,
                    option_b,
                    option_c,
                    option_d,
                    correct
                ))

            else:

                connection.execute("""
                    UPDATE quiz_questions
                    SET lesson_id = ?
                    WHERE id = ?
                """, (
                    lesson_id,
                    existing["id"]
                ))

    # ================= CREATE ADMIN =================

    admin = connection.execute(
        "SELECT id FROM users WHERE email = ?",
        ("admin@cybershield.com",)
    ).fetchone()

    if admin is None:

        # Override with ADMIN_PASSWORD in the environment for real deployments.
        admin_password = os.environ.get("ADMIN_PASSWORD", "Admin@123")

        connection.execute("""
            INSERT INTO users
            (name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
        """, (
            "Administrator",
            "admin@cybershield.com",
            generate_password_hash(admin_password),
            "admin"
        ))

    connection.commit()
    connection.close()


# ================= CAPTCHA =================

def generate_captcha():

    characters = string.ascii_letters + string.digits

    return ''.join(
        random.choices(characters, k=6)
    )


# ================= CSRF PROTECTION =================

def get_csrf_token():

    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)

    return session["csrf_token"]


def validate_csrf():

    submitted = request.form.get("csrf_token", "")
    expected = session.get("csrf_token", "")

    if not expected or not secrets.compare_digest(submitted, expected):
        abort(400, description="Invalid CSRF token.")


# ================= HOME =================

@app.route("/")
def index():
    return render_template("index.html")


# ================= REGISTER =================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        validate_csrf()

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:

            flash("Please fill all fields.")

            return redirect(url_for("register"))

        if len(password) < 8:

            flash("Password must be at least 8 characters long.")

            return redirect(url_for("register"))

        password_hash = generate_password_hash(password)

        conn = get_db()

        try:

            conn.execute("""
                INSERT INTO users
                (name, email, password_hash)
                VALUES (?, ?, ?)
            """, (name, email, password_hash))

            conn.commit()

            flash("Registration successful. Please login.")

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            flash("Email already registered.")

        finally:

            conn.close()

    return render_template(
        "register.html",
        csrf_token=get_csrf_token()
    )


# ================= LOGIN =================

@app.route("/login", methods=["GET", "POST"])
def login():

    if "captcha" not in session:
        session["captcha"] = generate_captcha()

    if request.method == "POST":

        validate_csrf()

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        captcha = request.form.get("captcha", "")

        if captcha != session.get("captcha"):

            flash("Invalid CAPTCHA.")

            session["captcha"] = generate_captcha()

            return redirect(url_for("login"))

        conn = get_db()

        user = conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(
            user["password_hash"],
            password
        ):

            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["role"] = user["role"]

            session.pop("captcha", None)

            if user["role"] == "admin":
                return redirect(url_for("admin"))

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

        session["captcha"] = generate_captcha()

    return render_template(
        "login.html",
        captcha=session["captcha"],
        csrf_token=get_csrf_token()
    )


# ================= LOGOUT =================

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.")

    return redirect(url_for("index"))


# ================= DASHBOARD =================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    lessons = get_lesson_progress(conn, session["user_id"])

    legacy_results = conn.execute("""
        SELECT id, score, total
        FROM quiz_results
        WHERE user_id = ? AND lesson_id IS NULL
        ORDER BY id DESC
    """, (session["user_id"],)).fetchall()

    conn.close()

    completed_scores = [
        lesson["latest_score"]
        for lesson in lessons
        if lesson["latest_score"] is not None
    ]

    stats = {
        "lessons": len(lessons),
        "chapters": sum(lesson["chapter_count"] for lesson in lessons),
        "questions": sum(lesson["question_count"] for lesson in lessons),
        "attempted": len(completed_scores),
        "average": (
            round(sum(completed_scores) / len(completed_scores), 1)
            if completed_scores
            else 0
        )
    }

    return render_template(
        "dashboard.html",
        lessons=lessons,
        legacy_results=legacy_results,
        stats=stats
    )


# ================= LESSONS =================

@app.route("/lessons")
def lessons():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    lessons_data = get_lesson_progress(conn, session["user_id"])

    conn.close()

    return render_template(
        "lessons.html",
        lessons=lessons_data
    )


# ================= SINGLE LESSON =================

@app.route("/lesson/<int:lesson_id>")
def lesson(lesson_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    lesson_data = conn.execute(
        "SELECT * FROM lessons WHERE id = ?",
        (lesson_id,)
    ).fetchone()

    if lesson_data is None:

        conn.close()

        flash("Lesson not found.")

        return redirect(url_for("lessons"))

    chapters = conn.execute("""
        SELECT id, title, content, position
        FROM chapters
        WHERE lesson_id = ?
        ORDER BY position, id
    """, (lesson_id,)).fetchall()

    latest_result = conn.execute("""
        SELECT score, total
        FROM quiz_results
        WHERE user_id = ? AND lesson_id = ?
        ORDER BY id DESC
        LIMIT 1
    """, (
        session["user_id"],
        lesson_id
    )).fetchone()

    conn.close()

    return render_template(
        "lesson.html",
        lesson=lesson_data,
        chapters=chapters,
        latest_result=latest_result
    )


# ================= SINGLE CHAPTER =================

@app.route("/lesson/<int:lesson_id>/chapter/<int:chapter_id>")
def chapter(lesson_id, chapter_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    lesson_data = conn.execute(
        "SELECT id, title FROM lessons WHERE id = ?",
        (lesson_id,)
    ).fetchone()

    chapter_data = conn.execute("""
        SELECT id, title, content, position
        FROM chapters
        WHERE id = ? AND lesson_id = ?
    """, (
        chapter_id,
        lesson_id
    )).fetchone()

    if lesson_data is None or chapter_data is None:

        conn.close()

        flash("Chapter not found.")

        return redirect(url_for("lesson", lesson_id=lesson_id))

    all_chapters = conn.execute("""
        SELECT id, title
        FROM chapters
        WHERE lesson_id = ?
        ORDER BY position, id
    """, (lesson_id,)).fetchall()

    conn.close()

    chapter_ids = [row["id"] for row in all_chapters]
    current_index = chapter_ids.index(chapter_id)

    previous_chapter = (
        all_chapters[current_index - 1]
        if current_index > 0
        else None
    )

    next_chapter = (
        all_chapters[current_index + 1]
        if current_index < len(all_chapters) - 1
        else None
    )

    return render_template(
        "chapter.html",
        lesson=lesson_data,
        chapter=chapter_data,
        chapter_number=current_index + 1,
        total_chapters=len(all_chapters),
        previous_chapter=previous_chapter,
        next_chapter=next_chapter
    )


# ================= QUIZ INDEX =================

@app.route("/quizzes")
def quizzes():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    lessons_data = get_lesson_progress(conn, session["user_id"])

    conn.close()

    return render_template(
        "quizzes.html",
        lessons=lessons_data
    )


@app.route("/quiz")
def quiz_index():
    return redirect(url_for("quizzes"))


# ================= LESSON QUIZ =================

@app.route("/quiz/<int:lesson_id>", methods=["GET", "POST"])
def quiz(lesson_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    lesson_data = conn.execute(
        "SELECT id, title FROM lessons WHERE id = ?",
        (lesson_id,)
    ).fetchone()

    if lesson_data is None:

        conn.close()

        flash("Lesson not found.")

        return redirect(url_for("quizzes"))

    questions = conn.execute("""
        SELECT id, question, option_a, option_b, option_c, option_d, correct_answer
        FROM quiz_questions
        WHERE lesson_id = ?
        ORDER BY id
    """, (lesson_id,)).fetchall()

    if not questions:

        conn.close()

        flash("No quiz questions are available for this lesson yet.")

        return redirect(url_for("quizzes"))

    if request.method == "POST":

        validate_csrf()

        score = 0

        for question in questions:
            question_id = question["id"]

            # Accept both names so older cached forms still score correctly.
            answer = (
                request.form.get(f"question_{question_id}")
                or request.form.get(f"q{question_id}")
            )

            if answer == question["correct_answer"]:
                score += 1

        total = len(questions)

        conn.execute("""
            INSERT INTO quiz_results
            (user_id, lesson_id, score, total)
            VALUES (?, ?, ?, ?)
        """, (
            session["user_id"],
            lesson_id,
            score,
            total
        ))

        conn.commit()
        conn.close()

        flash(
            f"{lesson_data['title']} quiz completed! "
            f"Your score: {score}/{total}"
        )

        return redirect(url_for("lesson", lesson_id=lesson_id))

    conn.close()

    return render_template(
        "quiz.html",
        lesson=lesson_data,
        questions=questions,
        csrf_token=get_csrf_token()
    )


# ================= ADMIN PANEL =================

@app.route("/admin")
def admin():

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    conn = get_db()

    users = conn.execute("""
        SELECT id, name, email, role
        FROM users
        ORDER BY id
    """).fetchall()

    results = conn.execute("""
        SELECT
            quiz_results.id,
            COALESCE(lessons.title, 'General (legacy)') AS lesson_title,
            quiz_results.score,
            quiz_results.total AS total_questions,
            users.name
        FROM quiz_results
        JOIN users
        ON quiz_results.user_id = users.id
        LEFT JOIN lessons
        ON quiz_results.lesson_id = lessons.id
        ORDER BY quiz_results.id DESC
    """).fetchall()

    lessons = conn.execute("""
        SELECT
            lessons.*,
            (
                SELECT COUNT(*)
                FROM chapters
                WHERE chapters.lesson_id = lessons.id
            ) AS chapter_count,
            (
                SELECT COUNT(*)
                FROM quiz_questions
                WHERE quiz_questions.lesson_id = lessons.id
            ) AS question_count
        FROM lessons
        ORDER BY lessons.id DESC
    """).fetchall()

    chapters = conn.execute("""
        SELECT
            chapters.id,
            chapters.title,
            lessons.title AS lesson_title
        FROM chapters
        JOIN lessons
        ON chapters.lesson_id = lessons.id
        ORDER BY chapters.id DESC
    """).fetchall()

    questions = conn.execute("""
        SELECT
            quiz_questions.id,
            quiz_questions.question,
            COALESCE(lessons.title, 'Unassigned') AS lesson_title
        FROM quiz_questions
        LEFT JOIN lessons
        ON quiz_questions.lesson_id = lessons.id
        ORDER BY quiz_questions.id DESC
    """).fetchall()

    conn.close()

    return render_template(
        "admin.html",
        users=users,
        results=results,
        lessons=lessons,
        chapters=chapters,
        questions=questions,
        csrf_token=get_csrf_token()
    )


# ================= ADMIN: LESSONS =================

@app.route("/admin/add-lesson", methods=["POST"])
def add_lesson():

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    validate_csrf()

    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not title or not content:

        flash("Please enter lesson title and content.")

        return redirect(url_for("admin"))

    conn = get_db()

    conn.execute("""
        INSERT INTO lessons (title, content)
        VALUES (?, ?)
    """, (title, content))

    conn.commit()
    conn.close()

    flash("Lesson added successfully.")

    return redirect(url_for("admin"))


@app.route("/admin/delete-lesson/<int:lesson_id>", methods=["POST"])
def delete_lesson(lesson_id):

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    validate_csrf()

    conn = get_db()

    # Delete children explicitly so older databases without FK support stay clean.
    conn.execute("DELETE FROM chapters WHERE lesson_id = ?", (lesson_id,))
    conn.execute("DELETE FROM quiz_questions WHERE lesson_id = ?", (lesson_id,))
    conn.execute("DELETE FROM quiz_results WHERE lesson_id = ?", (lesson_id,))
    conn.execute("DELETE FROM lessons WHERE id = ?", (lesson_id,))

    conn.commit()
    conn.close()

    flash("Lesson and its chapters/quiz were deleted.")

    return redirect(url_for("admin"))


# ================= ADMIN: CHAPTERS =================

@app.route("/admin/add-chapter", methods=["POST"])
def add_chapter():

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    validate_csrf()

    try:
        lesson_id = int(request.form.get("lesson_id", ""))
    except ValueError:
        lesson_id = 0

    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not lesson_id or not title or not content:

        flash("Please choose a lesson and enter chapter title and content.")

        return redirect(url_for("admin"))

    conn = get_db()

    lesson_exists = conn.execute(
        "SELECT id FROM lessons WHERE id = ?",
        (lesson_id,)
    ).fetchone()

    if lesson_exists is None:

        conn.close()

        flash("Selected lesson does not exist.")

        return redirect(url_for("admin"))

    next_position = conn.execute("""
        SELECT COALESCE(MAX(position), 0) + 1
        FROM chapters
        WHERE lesson_id = ?
    """, (lesson_id,)).fetchone()[0]

    conn.execute("""
        INSERT INTO chapters
        (lesson_id, title, content, position)
        VALUES (?, ?, ?, ?)
    """, (
        lesson_id,
        title,
        content,
        next_position
    ))

    conn.commit()
    conn.close()

    flash("Chapter added successfully.")

    return redirect(url_for("admin"))


@app.route("/admin/delete-chapter/<int:chapter_id>", methods=["POST"])
def delete_chapter(chapter_id):

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    validate_csrf()

    conn = get_db()

    conn.execute("DELETE FROM chapters WHERE id = ?", (chapter_id,))

    conn.commit()
    conn.close()

    flash("Chapter deleted successfully.")

    return redirect(url_for("admin"))


# ================= ADMIN: QUESTIONS =================

@app.route("/admin/add-question", methods=["POST"])
def add_question():

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    validate_csrf()

    try:
        lesson_id = int(request.form.get("lesson_id", ""))
    except ValueError:
        lesson_id = 0

    question = request.form.get("question", "").strip()
    option_a = request.form.get("option_a", "").strip()
    option_b = request.form.get("option_b", "").strip()
    option_c = request.form.get("option_c", "").strip()
    option_d = request.form.get("option_d", "").strip()
    correct_answer = request.form.get("correct_answer", "").strip().upper()

    fields = [
        question,
        option_a,
        option_b,
        option_c,
        option_d
    ]

    if (
        not lesson_id
        or not all(fields)
        or correct_answer not in ("A", "B", "C", "D")
    ):

        flash("Please complete all question fields and choose a valid answer.")

        return redirect(url_for("admin"))

    conn = get_db()

    lesson_exists = conn.execute(
        "SELECT id FROM lessons WHERE id = ?",
        (lesson_id,)
    ).fetchone()

    if lesson_exists is None:

        conn.close()

        flash("Selected lesson does not exist.")

        return redirect(url_for("admin"))

    conn.execute("""
        INSERT INTO quiz_questions
        (
            lesson_id,
            question,
            option_a,
            option_b,
            option_c,
            option_d,
            correct_answer
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        lesson_id,
        question,
        option_a,
        option_b,
        option_c,
        option_d,
        correct_answer
    ))

    conn.commit()
    conn.close()

    flash("Question added successfully.")

    return redirect(url_for("admin"))


@app.route("/admin/delete-question/<int:question_id>", methods=["POST"])
def delete_question(question_id):

    if session.get("role") != "admin":
        return redirect(url_for("login"))

    validate_csrf()

    conn = get_db()

    conn.execute("DELETE FROM quiz_questions WHERE id = ?", (question_id,))

    conn.commit()
    conn.close()

    flash("Question deleted successfully.")

    return redirect(url_for("admin"))


# ================= RUN APPLICATION =================

# Initialize database when application starts
init_db()


if __name__ == "__main__":
    app.run(
        debug=os.environ.get("FLASK_DEBUG") == "1"
    )
