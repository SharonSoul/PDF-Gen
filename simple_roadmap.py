from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.colors import HexColor

# Colors
DARK_BG = HexColor("#0F172A")
ACCENT_BLUE = HexColor("#3B82F6")
ACCENT_CYAN = HexColor("#06B6D4")
ACCENT_GREEN = HexColor("#10B981")
ACCENT_PURP = HexColor("#8B5CF6")
OFF_WHITE = HexColor("#F1F5F9")
TEXT_MAIN = HexColor("#1E293B")
WHITE = HexColor("#FFFFFF")

# Styles
def styles():
    s = getSampleStyleSheet()
    def ps(name, **kw): return ParagraphStyle(name, **kw)
    return {
        "title": ps("title", fontName="Helvetica-Bold", fontSize=32, textColor=WHITE, alignment=TA_CENTER, leading=38),
        "subtitle": ps("subtitle", fontName="Helvetica", fontSize=14, textColor=ACCENT_CYAN, alignment=TA_CENTER),
        "h1": ps("h1", fontName="Helvetica-Bold", fontSize=16, textColor=DARK_BG, spaceBefore=12, spaceAfter=6),
        "h2": ps("h2", fontName="Helvetica-Bold", fontSize=13, textColor=ACCENT_BLUE, spaceBefore=10, spaceAfter=4),
        "body": ps("body", fontName="Helvetica", fontSize=9.5, textColor=TEXT_MAIN, leading=14, alignment=TA_JUSTIFY, spaceAfter=6),
        "advice": ps("advice", fontName="Helvetica", fontSize=9, textColor=HexColor("#166534"), leading=13, leftIndent=8),
        "key": ps("key", fontName="Helvetica-Bold", fontSize=9.5, textColor=ACCENT_GREEN),
    }
ST = styles()

def spacer(h=4): return Spacer(1, h*mm)

def section_banner(text, color=ACCENT_BLUE, subtitle=""):
    from reportlab.platypus import Flowable
    class Banner(Flowable):
        def __init__(self):
            super().__init__()
            self.text = text
            self.color = color
            self.subtitle = subtitle
            self.width = 170*mm
            self.height = 16*mm if subtitle else 12*mm
        def draw(self):
            c = self.canv
            c.setFillColor(self.color)
            c.roundRect(0, 0, self.width, self.height, 4*mm, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont("Helvetica-Bold", 14)
            c.drawString(12*mm, self.height/2 - 3, self.text)
            if self.subtitle:
                c.setFont("Helvetica", 8.5)
                c.setFillColor(HexColor("#CBD5E1"))
                c.drawString(12*mm, 4, self.subtitle)
    return Banner()

def skill_table(title, items):
    rows = [[Paragraph(f"<b>{title}</b>", ST["h2"])]]
    for icon, topic, desc in items:
        rows.append([Paragraph(f"{icon} <b>{topic}</b> — {desc}", ST["body"])])
    t = Table(rows, colWidths=[170*mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), OFF_WHITE),
        ("TEXTCOLOR", (0,0), (-1,0), DARK_BG),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
        ("RIGHTPADDING", (0,0), (-1,-1), 10),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LINEBELOW", (0,0), (-1,-1), 0.5, HexColor("#E2E8F0")),
    ]))
    return t

def short_advice(text):
    return Paragraph(f"💡 <i>{text}</i>", ST["advice"])

# Build Story
story = []

# Cover
cover_content = [
    spacer(25),
    Paragraph("SIMPLIFIED", ST["title"]),
    Paragraph("WEB DEVELOPER", ST["title"]),
    Paragraph("ROADMAP", ParagraphStyle("big", fontName="Helvetica-Bold", fontSize=36, textColor=ACCENT_CYAN, alignment=TA_CENTER)),
    spacer(8),
    Paragraph("Start with HTML • CSS • JavaScript → Become Job-Ready", ST["subtitle"]),
    spacer(30),
    Paragraph("For Mentees • 2026 Edition", ParagraphStyle("cover_note", fontName="Helvetica-Oblique", fontSize=10, textColor=HexColor("#64748B"), alignment=TA_CENTER)),
]
cover = Table([[cover_content]], colWidths=[170*mm])
cover.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), DARK_BG),
    ("LEFTPADDING", (0,0), (-1,-1), 12),
    ("RIGHTPADDING", (0,0), (-1,-1), 12),
    ("TOPPADDING", (0,0), (-1,-1), 0),
    ("BOTTOMPADDING", (0,0), (-1,-1), 0),
]))
story.append(cover)
story.append(PageBreak())

# Introduction
story.append(section_banner("YOUR LEARNING JOURNEY", DARK_BG))
story.append(spacer(6))
story.append(Paragraph("You don’t need to learn everything at once. Follow this simple path step by step.", ST["body"]))
story.append(Paragraph("Master the foundations first — they are the most important. Then move to modern tools that companies actually use.", ST["body"]))
story.append(short_advice("Build small projects after every section. Practice > Theory."))
story.append(spacer(8))

# 1. Foundations
story.append(section_banner("1. FOUNDATIONS — HTML, CSS & JAVASCRIPT", ACCENT_BLUE, "The absolute must-learn first"))
story.append(spacer(4))

html_items = [
    ("🏗️", "Semantic HTML", "Proper structure with header, main, section, footer, forms"),
    ("🔗", "Links, Images, Forms", "Accessibility basics (alt text, labels)"),
]
story.append(skill_table("HTML — Structure of the Web", html_items))

css_items = [
    ("🎨", "Flexbox & Grid", "Modern layout systems — learn these deeply"),
    ("📱", "Responsive Design", "Media queries and mobile-first approach"),
    ("✨", "Animations & Transitions", "Simple hover effects and loading states"),
]
story.append(skill_table("CSS — Making It Beautiful", css_items))

js_items = [
    ("🔄", "Variables, Functions, Arrays, Objects", "ES6+ syntax (let/const, arrow functions, destructuring)"),
    ("🖱️", "DOM Manipulation & Events", "Click, input, form handling"),
    ("🌐", "Fetch API & Async/Await", "Getting data from APIs"),
]
story.append(skill_table("JavaScript — Making It Interactive", js_items))

story.append(short_advice("Spend 6–8 weeks here. Build: Personal portfolio, Todo list, Weather app (using public API)."))
story.append(Paragraph("Once you can build a responsive, interactive website with just HTML + CSS + JS, you are ready for the next step.", ST["body"]))
story.append(spacer(10))
story.append(PageBreak())

# 2. Modern Frontend
story.append(section_banner("2. MODERN FRONTEND", ACCENT_CYAN, "React + Tailwind + TypeScript + Next.js"))
story.append(spacer(4))

react_items = [
    ("⚛️", "Components & JSX", "Reusable pieces of UI"),
    ("🔄", "Hooks (useState, useEffect)", "Manage state and side effects"),
    ("🚦", "Routing with React Router", "Multiple pages in one app"),
]
story.append(skill_table("React — Build Dynamic UIs", react_items))

story.append(skill_table("Tailwind CSS", [
    ("🎨", "Utility-first classes", "Build beautiful UIs extremely fast"),
]))

story.append(skill_table("TypeScript", [
    ("🔒", "Basic Types & Interfaces", "Catch bugs early, write safer code"),
]))

next_items = [
    ("⚡", "App Router & Server Components", "Modern Next.js way"),
    ("📡", "Data Fetching & API Routes", "Full-stack features inside React"),
]
story.append(skill_table("Next.js — Production-Ready React", next_items))

story.append(short_advice("This combination (React + Tailwind + TypeScript + Next.js) is what most companies want in 2026."))
story.append(short_advice("Build: Blog, E-commerce product page, Dashboard with fake data."))
story.append(spacer(8))

# 3. Additional Frontend Skills
story.append(section_banner("3. ADDITIONAL FRONTEND SKILLS", ACCENT_GREEN))
story.append(spacer(4))
story.append(Paragraph("• Git & GitHub (version control)", ST["body"]))
story.append(Paragraph("• Basic testing (React Testing Library)", ST["body"]))
story.append(Paragraph("• Performance & Accessibility (Lighthouse scores)", ST["body"]))
story.append(Paragraph("• State management (Zustand is easiest)", ST["body"]))
story.append(short_advice("These make you professional and help you work in real teams."))
story.append(spacer(10))
story.append(PageBreak())

# 4. Backend Basics
story.append(section_banner("4. BACKEND BASICS (Light Introduction)", ACCENT_PURP))
story.append(spacer(4))
story.append(Paragraph("You don’t need to become a backend expert immediately, but you should understand how the frontend connects to a server.", ST["body"]))
story.append(Paragraph("Recommended path: Node.js + Express (because you already know JavaScript)", ST["body"]))
story.append(spacer(4))
story.append(Paragraph("Key things to learn:", ST["body"]))
story.append(Paragraph("• REST APIs", ST["body"]))
story.append(Paragraph("• Databases (PostgreSQL or MongoDB basics)", ST["body"]))
story.append(Paragraph("• Authentication (JWT or NextAuth)", ST["body"]))
story.append(short_advice("Start with simple CRUD APIs. Later connect them to your Next.js frontend."))
story.append(spacer(8))

# Final Advice & Projects
story.append(section_banner("FINAL ADVICE & NEXT STEPS", ACCENT_GREEN))
story.append(spacer(4))
story.append(Paragraph("1. Build 4–5 real projects and put them on GitHub.", ST["body"]))
story.append(Paragraph("2. Deploy everything (Vercel is free and easy for frontend + full-stack).", ST["body"]))
story.append(Paragraph("3. Create a clean portfolio website showcasing your projects.", ST["body"]))
story.append(Paragraph("4. Practice explaining your code — this helps in interviews.", ST["body"]))
story.append(spacer(6))
story.append(Paragraph("You are now ready to apply for junior frontend or full-stack roles!", ST["body"]))
story.append(short_advice("Consistency beats intensity. Code a little every day. You’ve got this!"))

# Generate PDF
doc = SimpleDocTemplate("Simplified_Web_Developer_Roadmap.pdf",
                        pagesize=A4,
                        leftMargin=20*mm, rightMargin=20*mm,
                        topMargin=15*mm, bottomMargin=15*mm)

doc.build(story)

print("✅ Simplified beautiful roadmap PDF created!")
print("   File name: Simplified_Web_Developer_Roadmap.pdf")
print("   Perfect for your mentees — clear, not overwhelming.")