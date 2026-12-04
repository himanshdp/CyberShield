"""Generate the CyberShield EDP pitch deck (14 slides) as a PowerPoint file."""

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
TOTAL_SLIDES = 14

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
            MSO_SHAPE.RECTANGLE, Inches(i), 0,
            Inches(0.008), Inches(SH)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = rgb(LINE)
        line.line.fill.background()

    for i in range(1, 8):
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 0, Inches(i),
            Inches(SW), Inches(0.008)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = rgb(LINE)
        line.line.fill.background()

    top_bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(SW), Inches(0.07)
    )
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = rgb(ACCENT)
    top_bar.line.fill.background()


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


def add_bullets(slide, x, y, w, h, items, size=13,
                color=MUTED, gap=6):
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
             accent=ACCENT, title_size=15, body_size=11.5):
    add_panel(slide, x, y, w, h)

    strip = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(x + 0.22), Inches(y + 0.16), Inches(0.5), Inches(0.045)
    )
    strip.fill.solid()
    strip.fill.fore_color.rgb = rgb(accent)
    strip.line.fill.background()

    add_text(slide, x + 0.22, y + 0.32, w - 0.44, 0.4,
             title, size=title_size, bold=True, color=accent)
    add_text(slide, x + 0.22, y + 0.8, w - 0.44, h - 0.92,
             body, size=body_size, color=MUTED)


def add_header(slide, kicker, title, subtitle=None):
    add_text(slide, 0.7, 0.42, 11.9, 0.3, kicker,
             size=11, color=ACCENT, bold=True, font="Consolas")
    add_text(slide, 0.7, 0.78, 11.9, 0.62, title,
             size=30, bold=True)
    if subtitle:
        add_text(slide, 0.7, 1.43, 11.9, 0.4, subtitle,
                 size=13.5, color=MUTED)


def add_footer(slide, number, speaker=""):
    left = f"SPEAKER: {speaker}" if speaker else "CyberShield · EDP Pitch Deck"
    add_text(slide, 0.7, 7.04, 9.4, 0.3, left,
             size=10.5, color=ACCENT, bold=True, font="Consolas")
    add_text(slide, 10.2, 7.06, 2.4, 0.26,
             f"CYBERSHIELD · {number:02d}/{TOTAL_SLIDES}",
             size=9, color=MUTED, align=PP_ALIGN.RIGHT,
             font="Consolas")


def add_arrow(slide, x, y):
    add_text(slide, x, y, 0.5, 0.5, "→",
             size=24, color=ACCENT, bold=True,
             align=PP_ALIGN.CENTER, font="Consolas")


def new_slide(kicker, title, subtitle, number, speaker):
    slide = prs.slides.add_slide(blank)
    set_background(slide)
    add_header(slide, kicker, title, subtitle)
    add_footer(slide, number, speaker)
    return slide


def set_notes(slide, speaker, points):
    text = f"SPEAKER: {speaker}\n\n" + "\n".join("• " + p for p in points)
    slide.notes_slide.notes_text_frame.text = text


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
         "THE TEAM · 6 MEMBERS", size=10.5, color=ACCENT,
         bold=True, font="Consolas")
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
    "Give the one-line idea first, then name the team.",
    "EDP expects Problem → Solution → Impact and the ask at the end.",
    "Kawasaki's 10/20/30 rule: about 10 slides, 20 minutes, large font. "
    "This deck has 14 slides; for a strict 10-slide version hide slides 9, 11 and 12.",
    "Tell the panel that each member will speak on their own assigned slides; "
    "the speaker name is printed at the bottom of every slide.",
])


# ================= SLIDE 2 — PROBLEM =================

slide = new_slide(
    "PROBLEM · RIGHT AFTER THE TITLE",
    "Awareness is the weak link",
    "One specific learner, not 'everyone': a first-year student who cannot "
    "tell a fake bank email from a real one.",
    2, ANALYST
)

add_panel(slide, 0.7, 1.95, 7.6, 2.6, fill=PANEL_DARK)
add_text(slide, 0.98, 2.16, 7.0, 0.28,
         "“PROBLEM STATEMENT”", size=11, color=ACCENT,
         bold=True, font="Consolas")
add_text(slide, 0.98, 2.55, 7.05, 1.75,
         "Many people are unaware of common cyber threats such as phishing, "
         "weak passwords, and online scams. This lack of awareness increases "
         "the risk of cybercrime. A cyber security awareness platform can "
         "educate users through interactive learning materials, quizzes, and "
         "simulated security scenarios.",
         size=13.5, color=TEXT)

add_panel(slide, 8.55, 1.95, 4.05, 2.6)
add_text(slide, 8.8, 2.16, 3.55, 0.28,
         "CUSTOMER AS HERO", size=11, color=PURPLE,
         bold=True, font="Consolas")
add_bullets(slide, 8.8, 2.6, 3.55, 1.8, [
    "First-year student, first smartphone",
    "Uses UPI and shared Wi-Fi",
    "Gets urgent 'verify your account' messages",
    "No one has taught her how to check",
], size=12)

add_panel(slide, 0.7, 4.78, 5.8, 1.65)
add_text(slide, 0.95, 4.98, 5.3, 0.3,
         "BEFORE", size=12, color=DANGER,
         bold=True, font="Consolas")
add_bullets(slide, 0.95, 5.35, 5.3, 0.95, [
    "Clicks first, thinks later",
    "Reuses one weak password",
    "Hesitates to report a mistake",
], size=12)

add_panel(slide, 6.8, 4.78, 5.8, 1.65)
add_text(slide, 7.05, 4.98, 5.3, 0.3,
         "DEFINE · HOW MIGHT WE…", size=12, color=GREEN,
         bold=True, font="Consolas")
add_bullets(slide, 7.05, 5.35, 5.3, 0.95, [
    "…help her spot a scam before clicking?",
    "…make one lesson change one habit?",
    "…show her progress she can trust?",
], size=12)

add_panel(slide, 0.7, 6.55, 11.9, 0.38, fill=PANEL_DARK)
add_text(slide, 0.95, 6.64, 11.4, 0.24,
         "A good problem statement names a user, a problem and a situation — "
         "not just a cool app idea.",
         size=10.5, color=ACCENT, align=PP_ALIGN.CENTER,
         font="Consolas")

set_notes(slide, ANALYST, [
    "Read the exact problem statement; do not paraphrase it away.",
    "The problem is frequent and painful, so it is a painkiller, not a vitamin.",
    "Name the hero as one student. The platform is the guide, not the hero.",
    "The 'How might we' line comes from the Define stage of Design Thinking.",
])


# ================= SLIDE 3 — IMPACT =================

slide = new_slide(
    "EXPECTED OUTCOME & IMPACT",
    "From unaware to prepared",
    "Story order for the pitch: Problem → Solution → Impact.",
    3, ANALYST
)

add_panel(slide, 0.7, 1.95, 11.9, 1.1, fill=PANEL_DARK)
add_text(slide, 0.98, 2.12, 11.3, 0.25,
         "EXPECTED OUTCOME", size=11, color=GREEN,
         bold=True, font="Consolas")
add_text(slide, 0.98, 2.48, 11.3, 0.45,
         "Improve cybersecurity awareness and promote safer digital habits.",
         size=20, color=TEXT, bold=True)

add_panel(slide, 0.7, 3.3, 5.8, 2.8)
add_text(slide, 0.95, 3.5, 5.3, 0.3,
         "BEFORE", size=13, color=DANGER,
         bold=True, font="Consolas")
add_bullets(slide, 0.95, 3.95, 5.3, 1.95, [
    "Cannot name a phishing signal",
    "Reuses passwords across sites",
    "Reading without practice",
    "No record of what improved",
], size=13)

add_panel(slide, 6.8, 3.3, 5.8, 2.8)
add_text(slide, 7.05, 3.5, 5.3, 0.3,
         "AFTER", size=13, color=GREEN,
         bold=True, font="Consolas")
add_bullets(slide, 7.05, 3.95, 5.3, 1.95, [
    "Spots fake links and urgent requests",
    "Builds unique passwords and uses MFA",
    "Practises recall in lesson quizzes",
    "Sees scores improve lesson by lesson",
], size=13)

add_panel(slide, 0.7, 6.35, 11.9, 0.5, fill=PANEL_DARK)
add_text(slide, 0.95, 6.47, 11.4, 0.26,
         "MEASURE IT:  quiz-score gains inside the app + repeated safe "
         "choices outside it. Never exaggerate results.",
         size=11, color=GREEN, bold=True,
         align=PP_ALIGN.CENTER, font="Consolas")

set_notes(slide, ANALYST, [
    "Quote the expected outcome exactly as given in the brief.",
    "The before/after pair is the story: the learner changes, not the technology.",
    "Impact is measured by scores and habits, not by the number of pages read.",
    "Be honest that long-term behaviour change would need a follow-up pilot.",
])


# ================= SLIDE 4 — SOLUTION & DEMO =================

slide = new_slide(
    "SOLUTION & DEMO",
    "Learn → Practise → Measure",
    "A guided loop that turns reading into recall and visible progress.",
    4, "Vaibhav Kawatra & Abhinav Sharma"
)

steps = [
    ("01", "Learn", "Short chapters explain one concept at a time.", ACCENT),
    ("02", "Practise", "Each lesson has its own focused quiz.", PURPLE),
    ("03", "Measure", "Scores are saved per lesson on the dashboard.", GREEN),
]
for i, (num, title, body, color) in enumerate(steps):
    x = 0.7 + i * 4.15
    add_panel(slide, x, 1.95, 3.75, 1.85)
    add_text(slide, x + 0.22, 2.15, 0.9, 0.5, num,
             size=27, color=color, bold=True, font="Consolas")
    add_text(slide, x + 1.0, 2.2, 2.5, 0.4, title,
             size=17, bold=True)
    add_text(slide, x + 0.22, 2.85, 3.3, 0.7, body,
             size=12, color=MUTED)
    if i < 2:
        add_arrow(slide, x + 3.78, 2.55)

add_text(slide, 0.7, 3.95, 11.9, 0.3,
         "BRIEF SCOPE:  learning modules  ·  quizzes  ·  password security "
         "checker  ·  phishing simulations  ·  separate user and admin login  ·  "
         "progress tracking",
         size=10, color=ACCENT, align=PP_ALIGN.CENTER,
         font="Consolas")

add_panel(slide, 0.7, 4.45, 11.9, 2.25, fill=PANEL_DARK)
bar = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0.9), Inches(4.62),
    Inches(11.5), Inches(0.36)
)
bar.fill.solid()
bar.fill.fore_color.rgb = rgb(PANEL)
bar.line.fill.background()
for i, color in enumerate([DANGER, AMBER, GREEN]):
    dot = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(1.12 + i * 0.25), Inches(4.74),
        Inches(0.1), Inches(0.1)
    )
    dot.fill.solid()
    dot.fill.fore_color.rgb = rgb(color)
    dot.line.fill.background()
add_text(slide, 1.95, 4.7, 5.0, 0.24,
         "cybershield.local / dashboard", size=10,
         color=MUTED, font="Consolas")
add_text(slide, 1.05, 5.12, 6.0, 0.32,
         "Command Center", size=16, bold=True)

for i, (value, label) in enumerate([
    ("04", "Lessons"), ("12", "Chapters"),
    ("12", "Questions"), ("00", "Attempted")
]):
    x = 1.05 + i * 2.05
    add_panel(slide, x, 5.55, 1.85, 0.55, fill=PANEL)
    add_text(slide, x + 0.12, 5.64, 0.6, 0.3,
             value, size=15, color=ACCENT, bold=True,
             font="Consolas")
    add_text(slide, x + 0.75, 5.68, 1.0, 0.22,
             label, size=8.5, color=MUTED)

for i, (label, width, color) in enumerate([
    ("Phishing quiz", 2.4, ACCENT),
    ("Password quiz", 1.6, PURPLE),
]):
    x = 9.05
    y = 5.55 + i * 0.45
    add_text(slide, x, y, 1.9, 0.22,
             label, size=9, color=MUTED)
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
    "Vaibhav: show the dark command-center UI, chapter cards and progress bars.",
    "Abhinav: explain that each lesson owns its chapters, questions and score.",
    "The password security checker and phishing simulations are named in the "
    "brief and are planned; the working build covers modules, quizzes, "
    "separate user/admin login and progress tracking.",
    "Keep the live demo short and have a screenshot or video backup ready.",
])


# ================= SLIDE 5 — MARKET SIZE =================

slide = new_slide(
    "MARKET SIZE · TAM / SAM / SOM",
    "Where the opportunity sits",
    "Segment first: who feels this problem most painfully?",
    5, PLATFORM
)

markets = [
    ("TAM", "Total Addressable Market",
     "Every learner who needs cyber awareness: schools, colleges and "
     "organisations everywhere.", ACCENT),
    ("SAM", "Serviceable Available Market",
     "Institutions we can actually reach with a lightweight web app and "
     "local-language content.", PURPLE),
    ("SOM", "Serviceable Obtainable Market",
     "The share we can win soon: one anchor college and three partner "
     "schools in Year 1.", GREEN),
]
for i, (code, title, body, color) in enumerate(markets):
    x = 0.7 + i * 4.15
    add_panel(slide, x, 2.0, 3.75, 2.6)
    add_text(slide, x + 0.25, 2.22, 3.2, 0.45,
             code, size=27, color=color, bold=True, font="Consolas")
    add_text(slide, x + 0.25, 2.78, 3.2, 0.35,
             title, size=13, bold=True)
    add_text(slide, x + 0.25, 3.25, 3.2, 1.1,
             body, size=12, color=MUTED)
    if i < 2:
        add_arrow(slide, x + 3.78, 3.0)

add_panel(slide, 0.7, 4.9, 11.9, 0.6, fill=PANEL_DARK)
add_text(slide, 0.95, 5.05, 11.4, 0.3,
         "BEACHHEAD MARKET:  win one local college + three schools before "
         "expanding to organisations.",
         size=12, color=ACCENT, bold=True,
         align=PP_ALIGN.CENTER, font="Consolas")

add_panel(slide, 0.7, 5.72, 11.9, 1.05)
add_text(slide, 0.95, 5.9, 11.3, 0.25,
         "PERSONA", size=11, color=PURPLE, bold=True,
         font="Consolas")
add_text(slide, 0.95, 6.23, 11.3, 0.4,
         "A first-year student preparing for placements: low confidence in "
         "cyber basics, shared device, active on UPI, learns best in short "
         "chapters with instant feedback.",
         size=12.5, color=TEXT)

set_notes(slide, PLATFORM, [
    "Define TAM, SAM and SOM out loud; do not present inflated numbers.",
    "A beachhead is a small first market we can win before expanding.",
    "Segmentation and a persona come straight from the EDP marketing module.",
    "Figures here are illustrative, so label them as such if asked.",
])


# ================= SLIDE 6 — BUSINESS MODEL =================

slide = new_slide(
    "BUSINESS MODEL · CANVAS + REVENUE",
    "How CyberShield creates and captures value",
    "A subscription service built on a recurring need.",
    6, LEADER
)

add_panel(slide, 0.7, 1.95, 11.9, 1.05, fill=PANEL_DARK)
add_text(slide, 0.98, 2.12, 11.3, 0.25,
         "ENTREPRENEURSHIP OPPORTUNITY", size=11,
         color=PURPLE, bold=True, font="Consolas")
add_text(slide, 0.98, 2.48, 11.3, 0.45,
         "Develop the platform into a subscription-based cybersecurity "
         "training service for schools, colleges, and organizations.",
         size=15, color=TEXT, bold=True)

add_panel(slide, 0.7, 3.2, 5.9, 3.15)
add_text(slide, 0.95, 3.4, 5.4, 0.28,
         "BUSINESS MODEL CANVAS · 9 BLOCKS",
         size=11, color=ACCENT, bold=True, font="Consolas")
bmc = [
    "Customer Segments", "Value Propositions", "Channels",
    "Customer Relationships", "Key Activities", "Key Resources",
    "Key Partners", "Revenue Streams", "Cost Structure",
]
for i, block in enumerate(bmc):
    col = i % 3
    row = i // 3
    x = 0.95 + col * 1.83
    y = 3.85 + row * 0.72
    add_panel(slide, x, y, 1.72, 0.6, fill=PANEL_DARK)
    add_text(slide, x + 0.1, y + 0.17, 1.52, 0.32,
             block, size=9.5, color=TEXT,
             align=PP_ALIGN.CENTER, bold=True)

add_panel(slide, 6.8, 3.2, 5.8, 3.15)
add_text(slide, 7.05, 3.4, 5.3, 0.28,
         "REVENUE STREAMS", size=11, color=PURPLE,
         bold=True, font="Consolas")
add_bullets(slide, 7.05, 3.8, 5.3, 1.85, [
    "Subscription: per-learner annual plans (core)",
    "Onboarding fee: branding and admin setup",
    "Premium modules: simulations, checker, certificates",
    "Analytics and reporting for administrators",
    "Support and content-refresh maintenance",
], size=11.5)
add_text(slide, 7.05, 5.78, 5.3, 0.42,
         "INDICATIVE INR: Schools ₹199–499 · Colleges ₹499–999 "
         "/ learner / year · Organizations custom quote",
         size=9.5, color=ACCENT, font="Consolas")

add_panel(slide, 0.7, 6.5, 11.9, 0.4, fill=PANEL_DARK)
add_text(slide, 0.95, 6.59, 11.4, 0.24,
         "Subscriptions work only when the need recurs — annual cyber "
         "training does.",
         size=11, color=GREEN, bold=True,
         align=PP_ALIGN.CENTER, font="Consolas")

set_notes(slide, LEADER, [
    "Quote the entrepreneurship opportunity exactly as written in the brief.",
    "The Business Model Canvas has nine blocks: it shows how value is created, "
    "delivered and captured.",
    "We chose subscription because institutions retrain learners every year.",
    "All INR figures are indicative and are not a live price list.",
])


# ================= SLIDE 7 — TRACTION =================

slide = new_slide(
    "TRACTION & VALIDATION",
    "What is already working",
    "Lean Startup loop: Build → Measure → Learn.",
    7, "Abhinav Sharma & Ritik Kumar"
)

for i, (value, label) in enumerate([
    ("04", "Lessons"), ("12", "Chapters"),
    ("12", "Quiz questions"), ("03", "Registered users")
]):
    x = 0.7 + i * 3.02
    add_panel(slide, x, 1.95, 2.75, 0.9)
    add_text(slide, x + 0.18, 2.1, 1.0, 0.4,
             value, size=25, color=ACCENT, bold=True,
             font="Consolas")
    add_text(slide, x + 1.15, 2.2, 1.45, 0.3,
             label, size=10.5, color=MUTED)

add_panel(slide, 0.7, 3.1, 5.8, 2.7)
add_text(slide, 0.95, 3.3, 5.3, 0.28,
         "BUILT", size=12, color=ACCENT,
         bold=True, font="Consolas")
add_bullets(slide, 0.95, 3.72, 5.3, 1.85, [
    "Flask routes, sessions and separate user/admin login",
    "Four lessons, twelve chapters, lesson-linked quizzes",
    "Admin panel to add or delete content without code",
    "Dashboard with per-lesson scores and averages",
    "Modern responsive security-operations UI",
], size=12)

add_panel(slide, 6.8, 3.1, 5.8, 2.7)
add_text(slide, 7.05, 3.3, 5.3, 0.28,
         "MEASURED & LEARNED", size=12, color=PURPLE,
         bold=True, font="Consolas")
add_bullets(slide, 7.05, 3.72, 5.3, 1.85, [
    "Quiz scoring and logout redirect corrected",
    "CSRF tokens, foreign keys and safe defaults added",
    "UI/flow checks passed on a copy of the app",
    "Legacy results retained, new results tagged by lesson",
    "Validated learning = evidence from real use, not opinion",
], size=12)

add_panel(slide, 0.7, 6.0, 11.9, 0.85, fill=PANEL_DARK)
add_text(slide, 0.95, 6.14, 11.4, 0.55,
         "NEXT VALIDATION:  pilot with one class; measure completion and score "
         "gain. PMF signal (Sean Ellis 40% rule): would users be very "
         "disappointed to lose it?",
         size=11, color=GREEN, align=PP_ALIGN.CENTER)

set_notes(slide, "Abhinav Sharma & Ritik Kumar", [
    "Abhinav: describe the build and the lesson-centric database.",
    "Ritik: explain that checks were run on a copy so the live database was safe.",
    "Be honest: there are no paying customers yet; traction is a working "
    "prototype plus test evidence.",
    "Product-market fit shows in repeat usage, not launch-day downloads.",
])


# ================= SLIDE 8 — COMPETITION =================

slide = new_slide(
    "COMPETITION & DIFFERENTIATION",
    "Why choose CyberShield?",
    "Compare categories first, then state the gap we occupy.",
    8, "Chitranshu Jain & Chandraveer Singh"
)

competitors = [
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
     "Free and familiar, but static, one-way and hard to measure.",
     ACCENT),
]
for (name, body, color), (x, y, w, h) in zip(
        competitors[:3],
        [(0.7, 1.95, 3.75, 1.5), (4.85, 1.95, 3.75, 1.5),
         (9.0, 1.95, 3.75, 1.5)]):
    add_card(slide, x, y, w, h, name, body, color,
             title_size=13.5, body_size=10.5)
for (name, body, color), x in zip(competitors[3:], (2.7, 6.9)):
    add_card(slide, x, 3.62, 3.75, 1.5, name, body, color,
             title_size=13.5, body_size=10.5)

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
    "Micro chapters + lesson-wise quizzes + per-lesson progress",
    "Admin controls content and local examples",
    "Affordable, self-hostable, lightweight stack",
], size=11)

set_notes(slide, "Chitranshu Jain & Chandraveer Singh", [
    "Chitranshu: group rivals by category instead of naming one direct rival.",
    "Chandraveer: positioning means finding a need big brands serve poorly.",
    "Our edge is affordability, local relevance and measurable progress.",
    "Do not claim we are better than enterprise tools at simulation depth.",
])


# ================= SLIDE 9 — PRODUCT DEVELOPMENT THEORY =================

slide = new_slide(
    "PRODUCT DEVELOPMENT · THEORY IN PRACTICE",
    "Design thinking, then Build–Measure–Learn",
    "Human-centred and iterative: Empathize → Define → Ideate → Prototype → Test.",
    9, FRONTEND
)

stages = [
    ("1", "Empathize", "Watch how a learner checks a suspicious message.", ACCENT),
    ("2", "Define", "Problem statement + 'How might we…?' question.", PURPLE),
    ("3", "Ideate", "Many ideas, then score them on cost and impact.", GREEN),
    ("4", "Prototype", "A clickable, high-fidelity web app.", DANGER),
    ("5", "Test", "Watch where users get stuck; loop back.", ACCENT),
]
for i, (num, title, body, color) in enumerate(stages):
    x = 0.7 + i * 2.52
    add_panel(slide, x, 2.0, 2.25, 2.8)
    add_text(slide, x + 0.2, 2.22, 0.6, 0.45,
             num, size=24, color=color, bold=True, font="Consolas")
    add_text(slide, x + 0.2, 2.8, 1.9, 0.35,
             title, size=14, bold=True)
    add_text(slide, x + 0.2, 3.3, 1.9, 1.2,
             body, size=11, color=MUTED)
    if i < 4:
        add_arrow(slide, x + 2.28, 3.1)

add_panel(slide, 0.7, 5.1, 5.8, 1.65)
add_text(slide, 0.95, 5.3, 5.3, 0.28,
         "LEAN STARTUP", size=12, color=ACCENT,
         bold=True, font="Consolas")
add_text(slide, 0.95, 5.7, 5.3, 0.8,
         "Build a small version → measure real responses → learn → decide "
         "what to change. Friends and family give biased feedback.",
         size=12, color=MUTED)

add_panel(slide, 6.8, 5.1, 5.8, 1.65)
add_text(slide, 7.05, 5.3, 5.3, 0.28,
         "OUR MVP CHOICE", size=12, color=PURPLE,
         bold=True, font="Consolas")
add_text(slide, 7.05, 5.7, 5.3, 0.8,
         "A working prototype plus a limited pilot: prove the lesson–quiz "
         "loop with one real class before adding premium features.",
         size=12, color=MUTED)

set_notes(slide, FRONTEND, [
    "Design Thinking starts with users, not with the newest technology.",
    "The process is iterative: we returned to Define and Prototype as we learned.",
    "An MVP tests the riskiest assumption at low cost, not every feature.",
    "Avoid leading questions when talking to users; ask about real past events.",
])


# ================= SLIDE 10 — TEAM =================

slide = new_slide(
    "TEAM & SPEAKING ROLES",
    "Six members, clear ownership",
    "Each member owns a topic and speaks to those slides.",
    10, LEADER
)

team = [
    (LEADER, "Team Leader",
     "Slides 1, 6, 10, 13, 14",
     "Vision, coordination, integration and the pitch; business model and ask.",
     ACCENT),
    (FRONTEND, "Frontend Developer (Co-Lead)",
     "Slides 4, 9",
     "Responsive templates, dark security-ops UI and the prototype story.",
     PURPLE),
    (BACKEND, "Backend Developer",
     "Slides 4, 7",
     "Flask routes, auth, database, lesson-wise quiz logic and scoring.",
     GREEN),
    (ANALYST, "Cybersecurity Analyst",
     "Slides 2, 3, 8",
     "Threat research, chapters and questions; problem, impact and competitors.",
     DANGER),
    (TESTING, "Testing Lead",
     "Slides 7, 11",
     "Test cases, security checks, bug tracking and release sign-off.",
     ACCENT),
    (PLATFORM, "Platform Research",
     "Slides 5, 8, 12",
     "Market sizing, hosting/domain/HTTPS research and go-to-market path.",
     PURPLE),
]

for i, (name, role, speaks, duty, color) in enumerate(team):
    col = i % 3
    row = i // 3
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
    "Introduce the team by name and role; the speaker label is on every slide.",
    "Complementary skills cover more work: content, build, design, testing, "
    "market and platform.",
    "Clear ownership follows RACI: one owner per deliverable, with hand-offs.",
    "Ask each member to stand or wave when their slides are introduced.",
])


# ================= SLIDE 11 — TESTING & SECURITY =================

slide = new_slide(
    "QUALITY & SECURITY BY DESIGN",
    "Reliable and safe by design",
    "A training platform should itself model good security.",
    11, TESTING
)

add_panel(slide, 0.7, 2.0, 5.8, 3.7)
add_text(slide, 0.95, 2.2, 5.3, 0.3,
         "TESTING", size=12, color=ACCENT,
         bold=True, font="Consolas")
add_bullets(slide, 0.95, 2.65, 5.3, 2.8, [
    "Public pages and stylesheet delivery",
    "Login, flash messages and role-gated admin pages",
    "Lesson, chapter, quiz and dashboard rendering",
    "Quiz submission and score display",
    "CSRF tokens on every POST form",
    "37 UI/flow checks passed on a copy of the app",
], size=12)

add_panel(slide, 6.8, 2.0, 5.8, 3.7)
add_text(slide, 7.05, 2.2, 5.3, 0.3,
         "SECURITY CONTROLS", size=12, color=PURPLE,
         bold=True, font="Consolas")
add_bullets(slide, 7.05, 2.65, 5.3, 2.8, [
    "Werkzeug password hashing, never plain text",
    "CSRF tokens on all POST forms",
    "Login CAPTCHA against casual bots",
    "Role-based admin routes",
    "Parameterized SQLite queries",
    "Debug off; secret key from environment",
], size=12)

add_panel(slide, 0.7, 5.9, 11.9, 0.85, fill=PANEL_DARK)
add_text(slide, 0.95, 6.04, 11.4, 0.55,
         "HONEST SCOPE:  these are classroom-grade controls. The text CAPTCHA "
         "is demo-level and would become an image CAPTCHA or managed "
         "challenge for a public launch.",
         size=11, color=AMBER, align=PP_ALIGN.CENTER)

set_notes(slide, TESTING, [
    "Explain that tests ran on a copied database, so the original data was safe.",
    "Group testing into functional, flow and security checks.",
    "Report failures honestly and show how each was fixed.",
    "If asked about production hardening, name image CAPTCHA, HTTPS and rate limiting.",
])


# ================= SLIDE 12 — PLATFORM & GTM =================

slide = new_slide(
    "PLATFORM RESEARCH & GO-TO-MARKET",
    "From local app to reachable service",
    "Researched path only — no deployment or domain purchase has been done.",
    12, PLATFORM
)

columns = [
    ("HOSTING", ACCENT, [
        "PythonAnywhere or a small VPS keeps SQLite persistent.",
        "Render / Railway need a persistent disk for the database.",
        "Production server: gunicorn or waitress, not Flask dev server.",
        "Set SECRET_KEY and ADMIN_PASSWORD as environment variables.",
    ]),
    ("DOMAIN & HTTPS", PURPLE, [
        "Buy a domain from any registrar.",
        "Point DNS at the host, or use a Cloudflare Tunnel CNAME.",
        "HTTPS terminates at Cloudflare or the host.",
        "A quick tunnel gives a temporary demo URL.",
    ]),
    ("GO-TO-MARKET", GREEN, [
        "Beachhead: one college + three schools.",
        "Channels: E-Cell demos, IIC events, word of mouth, referrals.",
        "Pilot first, then scale when repeat demand appears.",
        "Adapt examples and language to local threats.",
    ]),
]
for i, (title, color, items) in enumerate(columns):
    x = 0.7 + i * 4.15
    add_panel(slide, x, 2.0, 3.75, 3.6)
    add_text(slide, x + 0.25, 2.22, 3.2, 0.35,
             title, size=15, color=color, bold=True,
             font="Consolas")
    add_bullets(slide, x + 0.25, 2.8, 3.25, 2.5,
                items, size=11.5)

add_panel(slide, 0.7, 5.85, 11.9, 0.85, fill=PANEL_DARK)
add_text(slide, 0.95, 6.0, 11.4, 0.55,
         "NEXT STEP:  run the pilot, measure repeat usage, then decide on "
         "deployment. Trace the funnel: Awareness → Interest → Pilot → Purchase "
         "→ Retention → Referral.",
         size=11, color=GREEN, align=PP_ALIGN.CENTER)

set_notes(slide, PLATFORM, [
    "Make it clear this is a plan, not a deployed service.",
    "DNS points a domain to the public entry point; HTTPS secures it.",
    "SQLite is fine here if the host provides persistent storage.",
    "The funnel tells us where to fix leaks before spending on promotion.",
])


# ================= SLIDE 13 — FINANCIALS & ASK =================

slide = new_slide(
    "FINANCIALS & THE ASK",
    "What it costs and what we ask for",
    "Illustrative figures for classroom discussion — not a real fundraise.",
    13, LEADER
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
         "THE ASK & USE OF FUNDS", size=12, color=PURPLE,
         bold=True, font="Consolas")
add_text(slide, 7.05, 2.65, 5.3, 0.45,
         "Illustrative ask: ₹5 lakh for 12 months",
         size=15, color=TEXT, bold=True)
add_bullets(slide, 7.05, 3.25, 5.3, 2.2, [
    "40% content and instructional design",
    "25% hosting, security and domain",
    "20% pilot institutions and outreach",
    "15% testing, documentation and support",
], size=12)

add_panel(slide, 0.7, 5.9, 11.9, 0.85, fill=PANEL_DARK)
add_text(slide, 0.95, 6.04, 11.4, 0.55,
         "The EDP deck ends with the ask: state how much, and exactly how it "
         "will be spent. Every figure here is a teaching illustration.",
         size=11, color=GREEN, align=PP_ALIGN.CENTER)

set_notes(slide, LEADER, [
    "Define contribution margin and break-even before showing the numbers.",
    "The ₹5 lakh ask is illustrative for the assignment, not a real raise.",
    "Explain use of funds in percentages so the panel can see prioritisation.",
    "A jury scores against criteria; an investor wants evidence and a clear ask.",
])


# ================= SLIDE 14 — CLOSING =================

slide = new_slide(
    "CLOSING",
    "Problem → Solution → Impact",
    "Three takeaways and one clear next step.",
    14, LEADER
)

closing = [
    ("Problem", "People miss phishing, weak passwords and online scams "
     "because awareness is not practised.", ACCENT),
    ("Solution", "Short chapters, lesson-wise quizzes and a dashboard that "
     "makes progress visible.", PURPLE),
    ("Impact", "Safer digital habits, measurable scores and a subscription "
     "service for institutions.", GREEN),
]
for i, (title, body, color) in enumerate(closing):
    x = 0.7 + i * 4.15
    add_card(slide, x, 2.0, 3.75, 1.9, title, body, color,
             title_size=17, body_size=12)

add_panel(slide, 0.7, 4.2, 11.9, 0.9, fill=PANEL_DARK)
add_text(slide, 0.95, 4.38, 11.4, 0.22,
         "THE TEAM", size=10, color=ACCENT, bold=True,
         font="Consolas", align=PP_ALIGN.CENTER)
add_text(slide, 0.95, 4.7, 11.4, 0.28,
         "Himansh Purswani  ·  Vaibhav Kawatra  ·  Abhinav Sharma  ·  "
         "Chitranshu Jain  ·  Ritik Kumar  ·  Chandraveer Singh",
         size=12, color=TEXT, align=PP_ALIGN.CENTER)

add_panel(slide, 3.4, 5.45, 6.5, 0.7)
add_text(slide, 3.65, 5.66, 6.0, 0.3,
         "Thank you · Questions?", size=19, color=TEXT,
         bold=True, align=PP_ALIGN.CENTER)

add_text(slide, 0.7, 6.45, 11.9, 0.3,
         "NEXT:  pilot with one college and three schools, then measure "
         "repeat usage before deployment.",
         size=12, color=GREEN, align=PP_ALIGN.CENTER)

set_notes(slide, LEADER, [
    "Recap in the exact order EDP teaches: Problem → Solution → Impact.",
    "Invite questions and direct each member to their assigned topic.",
    "End with the next step: a measured pilot, not an unproven launch.",
    "Keep answers short and honest; if you do not know, offer to follow up.",
])


# ================= SAVE =================

output = r"C:\Users\user\Downloads\CyberShield\CyberShield\CyberShield_EDP_Pitch_Deck.pptx"
prs.save(output)
print(f"Saved: {output}")
print(f"Slides: {len(prs.slides)}")
