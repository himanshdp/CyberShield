"""Generate a 10-slide CyberShield EDP pitch deck (PowerPoint .pptx)."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR


# ================= THEME =================

BG = (5, 11, 22)
PANEL = (13, 27, 48)
PANEL_DARK = (8, 18, 34)
ACCENT = (34, 211, 238)
PURPLE = (167, 139, 250)
GREEN = (52, 211, 153)
DANGER = (251, 113, 133)
AMBER = (251, 191, 36)
TEXT = (248, 250, 252)
MUTED = (148, 163, 184)
LINE = (28, 52, 82)
GLOW_CYAN = (8, 44, 66)
GLOW_PURPLE = (29, 20, 56)

SW, SH = 13.333, 7.5
TOTAL_SLIDES = 10

LEADER = "Himansh Purswani"
FRONTEND = "Vaibhav Kawatra (Co-Lead)"
BACKEND = "Abhinav Sharma"
ANALYST = "Chitranshu Jain"
TESTING = "Ritik Kumar"
PLATFORM = "Chandraveer Singh"

prs = Presentation()
prs.slide_width = Inches(SW)
prs.slide_height = Inches(SH)
blank = prs.slide_layouts[6]


# ================= HELPERS =================

def rgb(color):
    return RGBColor(*color)


def set_background(slide):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(BG)

    for x, y, w, h, color in [
        (10.2, -1.8, 5.5, 5.5, GLOW_CYAN),
        (-2.0, 5.2, 5.5, 5.5, GLOW_PURPLE),
    ]:
        shape = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(w), Inches(h)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = rgb(color)
        shape.line.fill.background()

    for i in range(1, 14):
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(i), 0, Inches(0.008), Inches(SH)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = rgb(LINE)
        line.line.fill.background()

    for i in range(1, 8):
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 0, Inches(i), Inches(SW), Inches(0.008)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = rgb(LINE)
        line.line.fill.background()

    top = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(SW), Inches(0.07)
    )
    top.fill.solid()
    top.fill.fore_color.rgb = rgb(ACCENT)
    top.line.fill.background()


def add_text(slide, x, y, w, h, text, size=16, color=TEXT,
             bold=False, align=PP_ALIGN.LEFT, font="Segoe UI",
             valign=MSO_ANCHOR.TOP, italic=False):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = rgb(color)
    return box


def add_bullets(slide, x, y, w, h, items, size=12,
                color=MUTED, gap=5):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    for index, item in enumerate(items):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        bullet = p.add_run()
        bullet.text = "▸  "
        bullet.font.name = "Consolas"
        bullet.font.size = Pt(size)
        bullet.font.bold = True
        bullet.font.color.rgb = rgb(ACCENT)
        body = p.add_run()
        body.text = item
        body.font.name = "Segoe UI"
        body.font.size = Pt(size)
        body.font.color.rgb = rgb(color)
    return box


def add_panel(slide, x, y, w, h, fill=PANEL):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    shape.line.color.rgb = rgb(LINE)
    shape.line.width = Pt(0.8)
    return shape


def add_card(slide, x, y, w, h, title, body,
             accent=ACCENT, title_size=13.5, body_size=10.5):
    add_panel(slide, x, y, w, h)
    strip = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(x + 0.22), Inches(y + 0.15), Inches(0.48), Inches(0.045)
    )
    strip.fill.solid()
    strip.fill.fore_color.rgb = rgb(accent)
    strip.line.fill.background()
    add_text(slide, x + 0.22, y + 0.3, w - 0.44, 0.36,
             title, size=title_size, bold=True, color=accent)
    add_text(slide, x + 0.22, y + 0.76, w - 0.44, h - 0.86,
             body, size=body_size, color=MUTED)


def add_header(slide, kicker, title, subtitle=None):
    add_text(slide, 0.7, 0.42, 11.9, 0.3, kicker,
             size=11, color=ACCENT, bold=True, font="Consolas")
    add_text(slide, 0.7, 0.78, 11.9, 0.62, title,
             size=30, bold=True)
    if subtitle:
        add_text(slide, 0.7, 1.43, 11.9, 0.4, subtitle,
                 size=13, color=MUTED)


def add_footer(slide, number, speaker):
    add_text(slide, 0.7, 7.04, 9.4, 0.3,
             f"SPEAKER: {speaker}", size=10.5,
             color=ACCENT, bold=True, font="Consolas")
    add_text(slide, 10.2, 7.04, 2.4, 0.3,
             f"CYBERSHIELD · {number:02d}/{TOTAL_SLIDES}",
             size=9, color=MUTED, align=PP_ALIGN.RIGHT,
             font="Consolas")


def add_arrow(slide, x, y):
    add_text(slide, x, y, 0.5, 0.5, "→",
             size=22, color=ACCENT, bold=True,
             align=PP_ALIGN.CENTER, font="Consolas")


def new_slide(kicker, title, subtitle, number, speaker):
    slide = prs.slides.add_slide(blank)
    set_background(slide)
    add_header(slide, kicker, title, subtitle)
    add_footer(slide, number, speaker)
    return slide


def set_notes(slide, speaker, points):
    slide.notes_slide.notes_text_frame.text = (
        f"SPEAKER: {speaker}\n\n" + "\n".join("• " + p for p in points)
    )


# ================= SLIDE 1 — TITLE =================

slide = prs.slides.add_slide(blank)
set_background(slide)

add_text(slide, 0.85, 1.05, 7.0, 0.35,
         "MCA ENTREPRENEURSHIP DEVELOPMENT PROGRAM  ·  2026",
         size=11.5, color=ACCENT, bold=True, font="Consolas")
add_text(slide, 0.85, 1.55, 7.2, 1.0,
         "CyberShield", size=52, bold=True)
add_text(slide, 0.85, 2.58, 7.0, 0.45,
         "Cybersecurity Awareness Platform",
         size=21, color=PURPLE, bold=True)
add_text(slide, 0.85, 3.18, 6.7, 0.8,
         "One line: a subscription training service that turns cyber "
         "awareness into a measurable habit.",
         size=15, color=MUTED)

add_panel(slide, 0.85, 4.2, 6.65, 1.5, fill=PANEL_DARK)
add_text(slide, 1.1, 4.42, 6.15, 0.25,
         "THE TEAM · 6 MEMBERS", size=10.5,
         color=ACCENT, bold=True, font="Consolas")
add_text(slide, 1.1, 4.78, 6.15, 0.35,
         "Himansh Purswani (Leader)  ·  Vaibhav Kawatra (Frontend / Co-Lead)",
         size=11.5, color=TEXT)
add_text(slide, 1.1, 5.18, 6.15, 0.35,
         "Abhinav Sharma (Backend)  ·  Chitranshu Jain (Analyst)",
         size=11.5, color=TEXT)
add_text(slide, 1.1, 5.58, 6.15, 0.35,
         "Ritik Kumar (Testing)  ·  Chandraveer Singh (Platform Research)",
         size=11.5, color=TEXT)

add_panel(slide, 7.75, 1.2, 4.9, 4.7, fill=PANEL_DARK)
add_text(slide, 8.05, 1.48, 4.3, 0.3,
         "SHIELD STATUS", size=11, color=ACCENT,
         bold=True, font="Consolas")
for i, line in enumerate([
    "> initializing protocol...      OK",
    "> loading training modules      OK",
    "> phishing detection          ACTIVE",
    "> quiz engine                 READY",
    "> progress tracker            ON",
]):
    add_text(slide, 8.05, 2.0 + i * 0.48, 4.35, 0.3,
             line, size=10.5, color=TEXT, font="Consolas")
add_text(slide, 8.3, 4.75, 3.8, 0.75, "🛡",
         size=48, color=ACCENT, align=PP_ALIGN.CENTER)

add_footer(slide, 1, LEADER)
set_notes(slide, LEADER, [
    "Give the one-line idea, then name the team.",
    "This is a 10-slide version matching Kawasaki's 10/20/30 rule and the "
    "EDP slide sequence.",
    "Tell the panel that every slide footer names its speaker.",
])


# ================= SLIDE 2 — PROBLEM + WHAT IT HELPS IN + IMPACT =================

slide = new_slide(
    "PROBLEM · WHAT IT HELPS IN · IMPACT",
    "The awareness gap and what changes",
    "One learner: a first-year student who cannot tell a fake bank email "
    "from a real one.",
    2, ANALYST
)

add_panel(slide, 0.7, 1.95, 6.2, 3.1, fill=PANEL_DARK)
add_text(slide, 0.95, 2.14, 5.7, 0.28,
         "“PROBLEM STATEMENT”", size=11,
         color=ACCENT, bold=True, font="Consolas")
add_text(slide, 0.95, 2.5, 5.7, 1.95,
         "Many people are unaware of common cyber threats such as phishing, "
         "weak passwords, and online scams. This lack of awareness increases "
         "the risk of cybercrime. A cyber security awareness platform can "
         "educate users through interactive learning materials, quizzes, and "
         "simulated security scenarios.",
         size=12.5, color=TEXT)
add_text(slide, 0.95, 4.55, 5.7, 0.35,
         "How might we help her spot a scam before clicking?",
         size=11, color=GREEN, bold=True)

add_panel(slide, 7.1, 1.95, 5.5, 3.1)
add_text(slide, 7.35, 2.14, 5.0, 0.28,
         "CUSTOMER AS HERO · BEFORE → AFTER",
         size=11, color=PURPLE, bold=True, font="Consolas")
add_bullets(slide, 7.35, 2.55, 5.0, 2.3, [
    "BEFORE: clicks first, thinks later",
    "BEFORE: reuses one weak password",
    "BEFORE: hides a mistake",
    "AFTER: spots fake links and urgent requests",
    "AFTER: uses unique passwords and MFA",
    "AFTER: tracks progress lesson by lesson",
], size=11.5)

add_panel(slide, 0.7, 5.25, 11.9, 1.1, fill=PANEL_DARK)
add_text(slide, 0.95, 5.42, 11.4, 0.25,
         "EXPECTED OUTCOME", size=11,
         color=GREEN, bold=True, font="Consolas")
add_text(slide, 0.95, 5.76, 11.4, 0.38,
         "Improve cybersecurity awareness and promote safer digital habits.",
         size=17, color=TEXT, bold=True)
add_text(slide, 0.95, 6.15, 11.4, 0.2,
         "MEASURE: quiz-score gains inside the app + repeated safe choices "
         "outside it.",
         size=9.5, color=MUTED)

set_notes(slide, ANALYST, [
    "Read the exact problem statement; it comes straight from the brief.",
    "Name one learner as the hero; CyberShield is only the guide.",
    "The before/after lines are what the project helps in.",
    "Quote the exact expected outcome. Never exaggerate long-term impact.",
])


# ================= SLIDE 3 — SOLUTION & DEMO =================

slide = new_slide(
    "SOLUTION & DEMO",
    "Learn → Practise → Measure",
    "Theory in practice: Design Thinking stages, then Build–Measure–Learn.",
    3, "Vaibhav Kawatra & Abhinav Sharma"
)

for i, (num, title, body, color) in enumerate([
    ("01", "Learn", "Short chapters explain one concept at a time.", ACCENT),
    ("02", "Practise", "Each lesson has its own focused quiz.", PURPLE),
    ("03", "Measure", "Scores are saved per lesson on the dashboard.", GREEN),
]):
    x = 0.7 + i * 4.15
    add_panel(slide, x, 1.95, 3.75, 1.6)
    add_text(slide, x + 0.22, 2.12, 0.8, 0.4, num,
             size=24, color=color, bold=True, font="Consolas")
    add_text(slide, x + 0.95, 2.16, 2.5, 0.35,
             title, size=16, bold=True)
    add_text(slide, x + 0.22, 2.72, 3.3, 0.6,
             body, size=11, color=MUTED)
    if i < 2:
        add_arrow(slide, x + 3.78, 2.5)

add_text(slide, 0.7, 3.7, 11.9, 0.3,
         "BRIEF SCOPE:  learning modules  ·  quizzes  ·  password security "
         "checker  ·  phishing simulations  ·  separate user and admin login  ·  "
         "progress tracking",
         size=9.5, color=ACCENT, align=PP_ALIGN.CENTER,
         font="Consolas")

add_panel(slide, 0.7, 4.15, 11.9, 2.5, fill=PANEL_DARK)
bar = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0.9), Inches(4.32),
    Inches(11.5), Inches(0.34)
)
bar.fill.solid()
bar.fill.fore_color.rgb = rgb(PANEL)
bar.line.fill.background()
for i, color in enumerate([DANGER, AMBER, GREEN]):
    dot = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(1.12 + i * 0.25), Inches(4.43),
        Inches(0.1), Inches(0.1)
    )
    dot.fill.solid()
    dot.fill.fore_color.rgb = rgb(color)
    dot.line.fill.background()
add_text(slide, 1.95, 4.39, 5.0, 0.24,
         "cybershield.local / dashboard", size=10,
         color=MUTED, font="Consolas")
add_text(slide, 1.05, 4.85, 5.0, 0.3,
         "Command Center", size=16, bold=True)

for i, (value, label) in enumerate([
    ("04", "Lessons"), ("12", "Chapters"),
    ("12", "Questions"), ("00", "Attempted")
]):
    x = 1.05 + i * 2.05
    add_panel(slide, x, 5.28, 1.85, 0.55, fill=PANEL)
    add_text(slide, x + 0.12, 5.36, 0.6, 0.3,
             value, size=15, color=ACCENT, bold=True,
             font="Consolas")
    add_text(slide, x + 0.75, 5.4, 1.0, 0.22,
             label, size=8.5, color=MUTED)

for i, (label, width, color) in enumerate([
    ("Phishing quiz", 2.4, ACCENT),
    ("Password quiz", 1.6, PURPLE),
]):
    x = 9.05
    y = 5.28 + i * 0.45
    add_text(slide, x, y, 1.9, 0.22, label,
             size=9, color=MUTED)
    track = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y + 0.24),
        Inches(3.2), Inches(0.08)
    )
    track.fill.solid()
    track.fill.fore_color.rgb = rgb(LINE)
    track.line.fill.background()
    fill = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y + 0.24),
        Inches(width), Inches(0.08)
    )
    fill.fill.solid()
    fill.fill.fore_color.rgb = rgb(color)
    fill.line.fill.background()

set_notes(slide, "Vaibhav Kawatra & Abhinav Sharma", [
    "Vaibhav: show the chapter cards, dark UI and progress bars.",
    "Abhinav: explain how each lesson owns its chapters, questions and score.",
    "Design Thinking: Empathize → Define → Ideate → Prototype → Test; "
    "we returned to earlier stages as we learned.",
    "The password checker and phishing simulations are planned; the working "
    "build covers modules, quizzes, separate logins and progress tracking.",
])


# ================= SLIDE 4 — MARKET SIZE =================

slide = new_slide(
    "MARKET SIZE · TAM / SAM / SOM",
    "Where the opportunity sits",
    "Segment first: who feels this problem most painfully?",
    4, PLATFORM
)

for i, (code, title, body, color) in enumerate([
    ("TAM", "Total Addressable Market",
     "Every learner who needs cyber awareness: schools, colleges and "
     "organisations everywhere.", ACCENT),
    ("SAM", "Serviceable Available Market",
     "Institutions we can reach with a lightweight web app and "
     "local-language content.", PURPLE),
    ("SOM", "Serviceable Obtainable Market",
     "The share we can win soon: one anchor college and three partner "
     "schools in Year 1.", GREEN),
]):
    x = 0.7 + i * 4.15
    add_panel(slide, x, 2.0, 3.75, 2.5)
    add_text(slide, x + 0.25, 2.2, 3.2, 0.42,
             code, size=25, color=color, bold=True, font="Consolas")
    add_text(slide, x + 0.25, 2.72, 3.2, 0.32,
             title, size=12.5, bold=True)
    add_text(slide, x + 0.25, 3.15, 3.2, 1.1,
             body, size=11.5, color=MUTED)
    if i < 2:
        add_arrow(slide, x + 3.78, 2.95)

add_panel(slide, 0.7, 4.72, 11.9, 0.55, fill=PANEL_DARK)
add_text(slide, 0.95, 4.86, 11.4, 0.28,
         "BEACHHEAD MARKET:  win one local college + three schools before "
         "expanding to organisations.",
         size=11.5, color=ACCENT, bold=True,
         align=PP_ALIGN.CENTER, font="Consolas")

add_panel(slide, 0.7, 5.48, 11.9, 1.2)
add_text(slide, 0.95, 5.66, 11.3, 0.25,
         "PERSONA", size=11, color=PURPLE, bold=True,
         font="Consolas")
add_text(slide, 0.95, 6.0, 11.3, 0.5,
         "A first-year student preparing for placements: low confidence in "
         "cyber basics, shared device, active on UPI, learns best in short "
         "chapters with instant feedback.",
         size=12, color=TEXT)

set_notes(slide, PLATFORM, [
    "Define TAM, SAM and SOM; label the figures as illustrative.",
    "A beachhead is a small first market we can win before expanding.",
    "Segmentation and a persona come from the EDP marketing module.",
])


# ================= SLIDE 5 — BUSINESS MODEL + REVENUE =================

slide = new_slide(
    "BUSINESS MODEL · CANVAS + REVENUE",
    "How CyberShield creates and captures value",
    "A subscription service built on a recurring need.",
    5, LEADER
)

add_panel(slide, 0.7, 1.95, 11.9, 1.05, fill=PANEL_DARK)
add_text(slide, 0.98, 2.12, 11.3, 0.25,
         "ENTREPRENEURSHIP OPPORTUNITY", size=11,
         color=PURPLE, bold=True, font="Consolas")
add_text(slide, 0.98, 2.48, 11.3, 0.45,
         "Develop the platform into a subscription-based cybersecurity "
         "training service for schools, colleges, and organizations.",
         size=15, color=TEXT, bold=True)

add_panel(slide, 0.7, 3.15, 5.9, 3.15)
add_text(slide, 0.95, 3.35, 5.4, 0.28,
         "BUSINESS MODEL CANVAS · 9 BLOCKS",
         size=11, color=ACCENT, bold=True, font="Consolas")
for i, block in enumerate([
    "Customer Segments", "Value Propositions", "Channels",
    "Customer Relationships", "Key Activities", "Key Resources",
    "Key Partners", "Revenue Streams", "Cost Structure",
]):
    col, row = i % 3, i // 3
    x = 0.95 + col * 1.83
    y = 3.8 + row * 0.72
    add_panel(slide, x, y, 1.72, 0.6, fill=PANEL_DARK)
    add_text(slide, x + 0.1, y + 0.17, 1.52, 0.32,
             block, size=9.5, color=TEXT,
             align=PP_ALIGN.CENTER, bold=True)

add_panel(slide, 6.8, 3.15, 5.8, 3.15)
add_text(slide, 7.05, 3.35, 5.3, 0.28,
         "REVENUE STREAMS", size=11, color=PURPLE,
         bold=True, font="Consolas")
add_bullets(slide, 7.05, 3.75, 5.3, 1.8, [
    "Subscription: per-learner annual plans (core)",
    "Onboarding fee: branding and admin setup",
    "Premium modules: simulations, checker, certificates",
    "Analytics and reporting for administrators",
    "Support and content-refresh maintenance",
], size=11.5)
add_text(slide, 7.05, 5.75, 5.3, 0.42,
         "INDICATIVE INR: Schools ₹199–499 · Colleges ₹499–999 "
         "/ learner / year · Organizations custom quote",
         size=9.5, color=ACCENT, font="Consolas")

add_panel(slide, 0.7, 6.45, 11.9, 0.4, fill=PANEL_DARK)
add_text(slide, 0.95, 6.54, 11.4, 0.24,
         "Subscriptions work only when the need recurs — annual cyber "
         "training does.",
         size=11, color=GREEN, bold=True,
         align=PP_ALIGN.CENTER, font="Consolas")

set_notes(slide, LEADER, [
    "Quote the entrepreneurship opportunity exactly as in the brief.",
    "The Business Model Canvas has nine blocks: value creation, delivery "
    "and capture.",
    "Subscription fits because institutions retrain learners every year.",
    "All INR figures are indicative, not a live price list.",
])


# ================= SLIDE 6 — TRACTION + QUALITY =================

slide = new_slide(
    "TRACTION · QUALITY & SECURITY",
    "Built, measured and tested",
    "Lean Startup: Build → Measure → Learn.",
    6, "Abhinav Sharma & Ritik Kumar"
)

for i, (value, label) in enumerate([
    ("04", "Lessons"), ("12", "Chapters"),
    ("12", "Quiz questions"), ("03", "Registered users")
]):
    x = 0.7 + i * 3.02
    add_panel(slide, x, 1.95, 2.75, 0.8)
    add_text(slide, x + 0.18, 2.08, 1.0, 0.35,
             value, size=22, color=ACCENT, bold=True,
             font="Consolas")
    add_text(slide, x + 1.15, 2.15, 1.45, 0.28,
             label, size=10, color=MUTED)

add_panel(slide, 0.7, 2.95, 5.8, 2.6)
add_text(slide, 0.95, 3.14, 5.3, 0.28,
         "BUILT & TESTED", size=12,
         color=ACCENT, bold=True, font="Consolas")
add_bullets(slide, 0.95, 3.55, 5.3, 1.8, [
    "Flask routes, auth, separate user/admin login",
    "Four lessons, twelve chapters, lesson-linked quizzes",
    "Admin panel edits content without code changes",
    "Dashboard with per-lesson scores and averages",
    "37 UI/flow checks passed on a copy of the app",
], size=11.5)

add_panel(slide, 6.8, 2.95, 5.8, 2.6)
add_text(slide, 7.05, 3.14, 5.3, 0.28,
         "SECURITY CONTROLS", size=12,
         color=PURPLE, bold=True, font="Consolas")
add_bullets(slide, 7.05, 3.55, 5.3, 1.8, [
    "Werkzeug password hashing, never plain text",
    "CSRF tokens on all POST forms",
    "Login CAPTCHA against casual bots",
    "Role-based admin routes",
    "Parameterized SQL; debug off by default",
], size=11.5)

add_panel(slide, 0.7, 5.75, 11.9, 0.95, fill=PANEL_DARK)
add_text(slide, 0.95, 5.9, 11.4, 0.65,
         "HONEST SCOPE: text CAPTCHA is demo-level; upgrade for public launch. "
         "NEXT VALIDATION: pilot one class and measure score gain. PMF signal "
         "(Sean Ellis 40% rule): would users be very disappointed to lose it?",
         size=11, color=AMBER, align=PP_ALIGN.CENTER)

set_notes(slide, "Abhinav Sharma & Ritik Kumar", [
    "Abhinav: describe the build and the lesson-centric database.",
    "Ritik: tests ran on a copy so the original database stayed safe.",
    "Be honest: no paying customers yet; traction is a working prototype "
    "plus test evidence.",
    "Product-market fit shows in repeat usage, not launch-day downloads.",
])


# ================= SLIDE 7 — COMPETITION =================

slide = new_slide(
    "COMPETITION & DIFFERENTIATION",
    "Why choose CyberShield?",
    "Compare categories, then state the gap we occupy.",
    7, "Chitranshu Jain & Chandraveer Singh"
)

for (name, body, color), (x, y, w, h) in zip([
    ("KnowBe4",
     "Enterprise phishing simulation and training; strong but costly and "
     "complex for a small college.", ACCENT),
    ("Proofpoint SAT",
     "Awareness training tied to email security; corporate focus and heavy "
     "administration.", PURPLE),
    ("Google Interland / Phishing Quiz",
     "Free and engaging games, but short standalone experiences with no "
     "progress tracking.", GREEN),
    ("Coursera / Udemy",
     "Broad courses with certificates; long-form, not practice-first.",
     DANGER),
    ("Classroom PPT / Lectures",
     "Free and familiar, but static, one-way and hard to measure.", ACCENT),
], [(0.7, 1.95, 3.75, 1.5), (4.85, 1.95, 3.75, 1.5),
    (9.0, 1.95, 3.75, 1.5), (2.7, 3.62, 3.75, 1.5),
    (6.9, 3.62, 3.75, 1.5)]):
    add_card(slide, x, y, w, h, name, body, color)

add_panel(slide, 0.7, 5.35, 5.8, 1.45, fill=PANEL_DARK)
add_text(slide, 0.95, 5.52, 5.3, 0.28,
         "THE GAP", size=12, color=DANGER,
         bold=True, font="Consolas")
add_bullets(slide, 0.95, 5.88, 5.3, 0.8, [
    "Enterprise tools are expensive and heavy",
    "Free tools are shallow and unmeasured",
    "Lectures are static and one-way",
], size=11)

add_panel(slide, 6.8, 5.35, 5.8, 1.45, fill=PANEL_DARK)
add_text(slide, 7.05, 5.52, 5.3, 0.28,
         "OUR DIFFERENCE", size=12, color=GREEN,
         bold=True, font="Consolas")
add_bullets(slide, 7.05, 5.88, 5.3, 0.8, [
    "Micro chapters, lesson-wise quizzes, per-lesson progress",
    "Admin controls content and local examples",
    "Affordable, self-hostable, lightweight stack",
], size=11)

set_notes(slide, "Chitranshu Jain & Chandraveer Singh", [
    "Group rivals by category instead of naming one direct rival.",
    "Positioning means finding a need big brands serve poorly.",
    "Our edge is affordability, local relevance and measurable progress.",
    "Do not claim we beat enterprise tools at simulation depth.",
])


# ================= SLIDE 8 — TEAM =================

slide = new_slide(
    "TEAM & SPEAKING ROLES",
    "Six members, clear ownership",
    "Each member owns a topic and speaks to those slides.",
    8, LEADER
)

for i, (name, role, speaks, duty, color) in enumerate([
    (LEADER, "Team Leader", "Slides 1, 5, 8, 9, 10",
     "Vision, coordination, integration; business model, financials and ask.",
     ACCENT),
    (FRONTEND, "Frontend Developer (Co-Lead)", "Slide 3",
     "Responsive templates, dark security-ops UI and the prototype story.",
     PURPLE),
    (BACKEND, "Backend Developer", "Slides 3, 6",
     "Flask routes, auth, database, lesson-wise quiz logic and scoring.",
     GREEN),
    (ANALYST, "Cybersecurity Analyst", "Slides 2, 7",
     "Threat research, chapters and questions; problem, impact, competitors.",
     DANGER),
    (TESTING, "Testing Lead", "Slide 6",
     "Test cases, security checks, bug tracking and release sign-off.",
     ACCENT),
    (PLATFORM, "Platform Research", "Slides 4, 7",
     "Market sizing, hosting/domain research and go-to-market path.",
     PURPLE),
]):
    col, row = i % 3, i // 3
    x = 0.7 + col * 4.15
    y = 2.0 + row * 2.4
    add_panel(slide, x, y, 3.75, 2.15)
    add_text(slide, x + 0.22, y + 0.18, 3.3, 0.32,
             name, size=13, color=TEXT, bold=True)
    add_text(slide, x + 0.22, y + 0.55, 3.3, 0.45,
             role, size=12, color=color, bold=True)
    add_text(slide, x + 0.22, y + 1.03, 3.3, 0.25,
             speaks, size=10, color=ACCENT,
             bold=True, font="Consolas")
    add_text(slide, x + 0.22, y + 1.35, 3.3, 0.68,
             duty, size=10.5, color=MUTED)

set_notes(slide, LEADER, [
    "Introduce the team by name and role; speaker labels are on every slide.",
    "Complementary skills cover content, build, design, testing, market and platform.",
    "Clear ownership follows RACI: one owner per deliverable.",
    "Ask each member to stand or wave when their slides are introduced.",
])


# ================= SLIDE 9 — FINANCIALS =================

slide = new_slide(
    "FINANCIALS",
    "Unit economics and a base case",
    "Illustrative figures for classroom discussion — not a real fundraise.",
    9, LEADER
)

add_panel(slide, 0.7, 2.0, 5.8, 3.7)
add_text(slide, 0.95, 2.2, 5.3, 0.3,
         "UNIT ECONOMICS", size=12, color=ACCENT,
         bold=True, font="Consolas")
add_bullets(slide, 0.95, 2.65, 5.3, 2.85, [
    "Contribution = selling price − variable cost per learner",
    "Break-even units = fixed costs ÷ contribution per unit",
    "Illustration: ₹499 price − ₹50 variable = ₹449 contribution",
    "₹2,00,000 fixed costs ÷ ₹449 ≈ 446 learners to break even",
    "Compare LTV with CAC; about 3:1 is healthy",
    "Cash is not profit: runway = cash ÷ monthly net burn",
], size=11.5)

add_panel(slide, 6.8, 2.0, 5.8, 3.7)
add_text(slide, 7.05, 2.2, 5.3, 0.3,
         "BASE CASE PROJECTION", size=12,
         color=PURPLE, bold=True, font="Consolas")
add_bullets(slide, 7.05, 2.65, 5.3, 2.85, [
    "500 learners × ₹499 = ₹2,49,500 revenue",
    "Variable cost (hosting/support) ≈ ₹25,000",
    "Contribution ≈ ₹2,24,500",
    "Fixed cost (content, upkeep) ≈ ₹2,00,000",
    "Illustrative net ≈ ₹24,500 in Year 1",
    "Projection = customers × spend × repeat purchases",
], size=11.5)

add_panel(slide, 0.7, 5.9, 11.9, 0.85, fill=PANEL_DARK)
add_text(slide, 0.95, 6.04, 11.4, 0.55,
         "Test a few realistic scenarios before committing. Higher price "
         "lowers break-even; higher fixed costs raise it.",
         size=11, color=GREEN, align=PP_ALIGN.CENTER)

set_notes(slide, LEADER, [
    "Define contribution margin and break-even before showing numbers.",
    "All figures are teaching illustrations, not forecasts.",
    "Projections must be built on clear assumptions and tested scenarios.",
    "Watch cash and runway, not just accounting profit.",
])


# ================= SLIDE 10 — THE ASK & CLOSING =================

slide = new_slide(
    "THE ASK & CLOSING",
    "How we use support",
    "The EDP deck ends with a specific ask.",
    10, LEADER
)

add_panel(slide, 0.7, 2.0, 5.8, 3.0)
add_text(slide, 0.95, 2.2, 5.3, 0.3,
         "THE ASK", size=12, color=PURPLE,
         bold=True, font="Consolas")
add_text(slide, 0.95, 2.65, 5.3, 0.45,
         "Illustrative ask: ₹5 lakh for 12 months",
         size=16, color=TEXT, bold=True)
add_bullets(slide, 0.95, 3.3, 5.3, 1.5, [
    "40% content and instructional design",
    "25% hosting, security and domain",
    "20% pilot institutions and outreach",
    "15% testing, documentation and support",
], size=12)

add_panel(slide, 6.8, 2.0, 5.8, 3.0)
add_text(slide, 7.05, 2.2, 5.3, 0.3,
         "TAKEAWAYS & NEXT STEP", size=12,
         color=GREEN, bold=True, font="Consolas")
add_bullets(slide, 7.05, 2.65, 5.3, 2.1, [
    "PROBLEM: awareness is not practised",
    "SOLUTION: chapters + quizzes + progress",
    "IMPACT: safer habits, measurable scores",
    "NEXT: pilot one college + three schools",
    "Measure repeat usage before deployment",
], size=12)

add_panel(slide, 0.7, 5.25, 11.9, 0.7, fill=PANEL_DARK)
add_text(slide, 0.95, 5.41, 11.4, 0.22,
         "THE TEAM", size=10, color=ACCENT, bold=True,
         font="Consolas", align=PP_ALIGN.CENTER)
add_text(slide, 0.95, 5.7, 11.4, 0.22,
         "Himansh Purswani  ·  Vaibhav Kawatra  ·  Abhinav Sharma  ·  "
         "Chitranshu Jain  ·  Ritik Kumar  ·  Chandraveer Singh",
         size=11.5, color=TEXT, align=PP_ALIGN.CENTER)

add_panel(slide, 3.4, 6.15, 6.5, 0.6)
add_text(slide, 3.65, 6.3, 6.0, 0.3,
         "Thank you · Questions?", size=18,
         color=TEXT, bold=True, align=PP_ALIGN.CENTER)

set_notes(slide, LEADER, [
    "State the ask and the exact use of funds; that is how the EDP deck ends.",
    "Recap in order: Problem → Solution → Impact.",
    "Invite questions and direct each member to their assigned topic.",
    "Watch the funnel: Awareness → Interest → Pilot → Purchase → Retention "
    "→ Referral; fix the biggest leak before promoting.",
    "Keep answers short and honest; offer to follow up if you do not know.",
])


# ================= SAVE =================

output = r"C:\Users\user\Downloads\CyberShield\CyberShield\CyberShield_10_Slide_Pitch_Deck.pptx"
prs.save(output)
print(f"Saved: {output}")
print(f"Slides: {len(prs.slides)}")
