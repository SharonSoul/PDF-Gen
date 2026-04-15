# ────────────────────────────────────────────────────────────────
# FULL STACK WEB DEVELOPER ROADMAP – COMPLETE PDF GENERATOR
# Continuation + Full Script (copy the entire code below into one .py file)
# Run with: pip install reportlab   then   python roadmap.py
# Generates: Full_Stack_Web_Developer_Roadmap.pdf (A4, professional design)
# ────────────────────────────────────────────────────────────────

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import Flowable
from reportlab.lib.colors import HexColor

# ── Color Palette ──────────────────────────────────────────────
DARK_BG = HexColor("#0F172A")
ACCENT_BLUE = HexColor("#3B82F6")
ACCENT_CYAN = HexColor("#06B6D4")
ACCENT_PURP = HexColor("#8B5CF6")
ACCENT_GREEN = HexColor("#10B981")
ACCENT_ORG = HexColor("#F59E0B")
ACCENT_RED = HexColor("#EF4444")
LIGHT_SLATE = HexColor("#CBD5E1")
MID_SLATE = HexColor("#64748B")
CARD_BG = HexColor("#1E293B")
WHITE = HexColor("#FFFFFF")
OFF_WHITE = HexColor("#F1F5F9")
TEXT_MAIN = HexColor("#1E293B")
TEXT_SOFT = HexColor("#475569")

# ── Custom Flowables ──────────────────────────────────────────
class ColorRect(Flowable):
    def __init__(self, w, h, color):
        super().__init__()
        self.width, self.height, self.color = w, h, color
    def draw(self):
        self.canv.setFillColor(self.color)
        self.canv.rect(0, 0, self.width, self.height, fill=1, stroke=0)

class SectionBanner(Flowable):
    def __init__(self, text, bg_color, text_color=WHITE, width=170*mm, height=14*mm, subtitle=""):
        super().__init__()
        self.text = text
        self.subtitle = subtitle
        self.bg = bg_color
        self.tc = text_color
        self.width = width
        self.height = height if not subtitle else height + 6*mm
    def draw(self):
        c = self.canv
        c.setFillColor(self.bg)
        c.roundRect(0, 0, self.width, self.height, 4*mm, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFillAlpha(0.15)
        c.roundRect(0, 0, 8*mm, self.height, 4*mm, fill=1, stroke=0)
        c.rect(4*mm, 0, 4*mm, self.height, fill=1, stroke=0)
        c.setFillAlpha(1)
        c.setFillColor(self.tc)
        c.setFont("Helvetica-Bold", 13)
        y = self.height - 9*mm if self.subtitle else self.height/2 - 4
        c.drawString(12*mm, y, self.text)
        if self.subtitle:
            c.setFont("Helvetica", 8.5)
            c.setFillColor(HexColor("#CBD5E1"))
            c.drawString(12*mm, self.height - 15*mm, self.subtitle)

class TagBadge(Flowable):
    def __init__(self, text, bg=ACCENT_BLUE, fg=WHITE, font_size=7.5):
        super().__init__()
        self.text = text
        self.bg = bg
        self.fg = fg
        self.fs = font_size
        self.width = len(text) * font_size * 0.6 + 8*mm
        self.height = 5.5*mm
    def draw(self):
        c = self.canv
        c.setFillColor(self.bg)
        c.roundRect(0, 0, self.width, self.height, 2.5*mm, fill=1, stroke=0)
        c.setFillColor(self.fg)
        c.setFont("Helvetica-Bold", self.fs)
        c.drawString(4*mm, 1.5*mm, self.text)

# ── Style Factory ─────────────────────────────────────────────
def styles():
    base = getSampleStyleSheet()
    def s(name, **kw):
        return ParagraphStyle(name, **kw)
    return {
        "cover_title": s("cover_title", fontName="Helvetica-Bold", fontSize=34, textColor=WHITE, alignment=TA_CENTER, leading=40, spaceAfter=6),
        "cover_sub": s("cover_sub", fontName="Helvetica", fontSize=14, textColor=ACCENT_CYAN, alignment=TA_CENTER, leading=18, spaceAfter=4),
        "cover_note": s("cover_note", fontName="Helvetica", fontSize=10, textColor=LIGHT_SLATE, alignment=TA_CENTER, leading=14),
        "h1": s("h1", fontName="Helvetica-Bold", fontSize=18, textColor=DARK_BG, spaceBefore=6, spaceAfter=4, leading=22),
        "h2": s("h2", fontName="Helvetica-Bold", fontSize=13, textColor=DARK_BG, spaceBefore=8, spaceAfter=3, leading=17),
        "h3": s("h3", fontName="Helvetica-Bold", fontSize=10.5, textColor=ACCENT_BLUE, spaceBefore=5, spaceAfter=2, leading=14),
        "h3_green": s("h3_green", fontName="Helvetica-Bold", fontSize=10.5, textColor=ACCENT_GREEN, spaceBefore=5, spaceAfter=2, leading=14),
        "h3_purple": s("h3_purple", fontName="Helvetica-Bold", fontSize=10.5, textColor=ACCENT_PURP, spaceBefore=5, spaceAfter=2, leading=14),
        "h3_orange": s("h3_orange", fontName="Helvetica-Bold", fontSize=10.5, textColor=ACCENT_ORG, spaceBefore=5, spaceAfter=2, leading=14),
        "body": s("body", fontName="Helvetica", fontSize=9.5, textColor=TEXT_MAIN, leading=15, spaceAfter=4, alignment=TA_JUSTIFY),
        "body_w": s("body_w", fontName="Helvetica", fontSize=9.5, textColor=WHITE, leading=14, spaceAfter=3),
        "bullet": s("bullet", fontName="Helvetica", fontSize=9, textColor=TEXT_MAIN, leading=14, leftIndent=12, spaceAfter=2, bulletIndent=2, bulletFontName="Helvetica"),
        "bullet_w": s("bullet_w", fontName="Helvetica", fontSize=9, textColor=OFF_WHITE, leading=13, leftIndent=12, spaceAfter=2),
        "caption": s("caption", fontName="Helvetica-Oblique", fontSize=8, textColor=MID_SLATE, alignment=TA_CENTER, spaceAfter=4),
        "recommended": s("recommended", fontName="Helvetica-Bold", fontSize=9, textColor=ACCENT_GREEN, leading=13, spaceAfter=2),
        "note_box": s("note_box", fontName="Helvetica", fontSize=9, textColor=HexColor("#92400E"), leading=13, spaceAfter=2),
        "toc": s("toc", fontName="Helvetica", fontSize=10, textColor=TEXT_MAIN, leading=17, leftIndent=6),
        "toc_h": s("toc_h", fontName="Helvetica-Bold", fontSize=11, textColor=DARK_BG, leading=17),
        "pill_label": s("pill_label", fontName="Helvetica-Bold", fontSize=8, textColor=WHITE, leading=10),
    }
ST = styles()

# ── Helper builders ───────────────────────────────────────────
def spacer(h_mm=4):
    return Spacer(1, h_mm * mm)

def hr(color=ACCENT_BLUE, thickness=0.6):
    return HRFlowable(width="100%", thickness=thickness, color=color, spaceAfter=4)

def section_banner(text, color=ACCENT_BLUE, subtitle=""):
    return SectionBanner(text, color, subtitle=subtitle)

def card_table(rows, col_widths, bg=OFF_WHITE, header_bg=ACCENT_BLUE):
    ts = TableStyle([
        ("BACKGROUND", (0,0), (-1,0), header_bg),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 9),
        ("BACKGROUND", (0,1), (-1,-1), bg),
        ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
        ("FONTSIZE", (0,1), (-1,-1), 8.5),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[OFF_WHITE, HexColor("#E2E8F0")]),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 7),
        ("RIGHTPADDING", (0,0), (-1,-1), 7),
        ("GRID", (0,0), (-1,-1), 0.3, HexColor("#CBD5E1")),
        ("ROUNDEDCORNERS", [4]),
    ])
    t = Table(rows, colWidths=col_widths)
    t.setStyle(ts)
    return t

def dark_card(content_rows, col_widths):
    ts = TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), CARD_BG),
        ("TEXTCOLOR", (0,0), (-1,-1), OFF_WHITE),
        ("FONTNAME", (0,0), (-1,-1), "Helvetica"),
        ("FONTSIZE", (0,0), (-1,-1), 8.5),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING",(0,0),(-1,-1), 6),
        ("LEFTPADDING",(0,0), (-1,-1), 7),
        ("RIGHTPADDING",(0,0),(-1,-1), 7),
        ("GRID", (0,0), (-1,-1), 0.3, HexColor("#334155")),
    ])
    t = Table(content_rows, colWidths=col_widths)
    t.setStyle(ts)
    return t

def tip_box(text, color=ACCENT_ORG):
    bg = HexColor("#FFFBEB")
    content = [[Paragraph(f"<b>💡 Tip:</b> {text}", ST["note_box"])]]
    ts = TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), bg),
        ("LEFTPADDING",(0,0),(-1,-1), 10),
        ("RIGHTPADDING",(0,0),(-1,-1), 10),
        ("TOPPADDING", (0,0),(-1,-1), 7),
        ("BOTTOMPADDING",(0,0),(-1,-1), 7),
        ("LINECOLOR", (0,0), (0,-1), color),
        ("LINEBEFORE", (0,0), (0,-1), 3, color),
        ("ROUNDEDCORNERS", [3]),
    ])
    t = Table(content, colWidths=[170*mm])
    t.setStyle(ts)
    return t

def info_box(text, bg=HexColor("#EFF6FF"), border=ACCENT_BLUE):
    content = [[Paragraph(text, ParagraphStyle("ib", fontName="Helvetica", fontSize=9, textColor=HexColor("#1E40AF"), leading=13))]]
    ts = TableStyle([
        ("BACKGROUND", (0,0),(-1,-1), bg),
        ("LEFTPADDING",(0,0),(-1,-1), 10),
        ("RIGHTPADDING",(0,0),(-1,-1), 10),
        ("TOPPADDING", (0,0),(-1,-1), 7),
        ("BOTTOMPADDING",(0,0),(-1,-1), 7),
        ("LINEBEFORE", (0,0),(0,-1), 3, border),
    ])
    t = Table(content, colWidths=[170*mm])
    t.setStyle(ts)
    return t

def green_box(text):
    content = [[Paragraph(text, ParagraphStyle("gb", fontName="Helvetica", fontSize=9, textColor=HexColor("#064E3B"), leading=13))]]
    ts = TableStyle([
        ("BACKGROUND", (0,0),(-1,-1), HexColor("#ECFDF5")),
        ("LEFTPADDING",(0,0),(-1,-1), 10),
        ("RIGHTPADDING",(0,0),(-1,-1), 10),
        ("TOPPADDING", (0,0),(-1,-1), 7),
        ("BOTTOMPADDING",(0,0),(-1,-1), 7),
        ("LINEBEFORE", (0,0),(0,-1), 3, ACCENT_GREEN),
    ])
    t = Table(content, colWidths=[170*mm])
    t.setStyle(ts)
    return t

def skill_row(icon, name, desc, level_color=ACCENT_BLUE, time_est=""):
    name_p = Paragraph(f"<b>{icon} {name}</b>", ParagraphStyle("sr_n", fontName="Helvetica-Bold", fontSize=9.5, textColor=DARK_BG, leading=12))
    desc_p = Paragraph(desc, ParagraphStyle("sr_d", fontName="Helvetica", fontSize=8.5, textColor=TEXT_SOFT, leading=12))
    time_p = Paragraph(time_est, ParagraphStyle("sr_t", fontName="Helvetica-Bold", fontSize=8, textColor=level_color, leading=12))
    inner = Table([[name_p],[desc_p]], colWidths=[120*mm])
    inner.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),1),("BOTTOMPADDING",(0,0),(-1,-1),1),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0)]))
    row = Table([[inner, time_p]], colWidths=[128*mm, 38*mm])
    row.setStyle(TableStyle([
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("BACKGROUND",(0,0),(-1,-1), OFF_WHITE),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
        ("LINEBEFORE",(0,0),(0,-1), 3, level_color),
        ("LINEBELOW",(0,0),(-1,-1),0.3, HexColor("#E2E8F0")),
    ]))
    return row

# ── Cover Page ────────────────────────────────────────────────
def cover_page():
    story = []
    cover_content = [
        spacer(18),
        Paragraph("FULL STACK", ST["cover_title"]),
        Paragraph("WEB DEVELOPER", ST["cover_title"]),
        Paragraph("ROADMAP", ParagraphStyle("rt2", fontName="Helvetica-Bold", fontSize=34, textColor=ACCENT_CYAN, alignment=TA_CENTER, leading=40, spaceAfter=10)),
        spacer(4),
        HRFlowable(width="60%", thickness=1.5, color=ACCENT_BLUE, hAlign="CENTER", spaceAfter=10),
        spacer(2),
        Paragraph("Frontend · Backend · Architecture · Career Paths", ST["cover_sub"]),
        spacer(6),
        Paragraph("A comprehensive guide for aspiring developers —", ST["cover_note"]),
        Paragraph("from the very first line of HTML to production-ready systems.", ST["cover_note"]),
        spacer(20),
        Paragraph("Prepared for Mentees • 2025 Edition", ParagraphStyle("ed", fontName="Helvetica-Oblique", fontSize=9, textColor=MID_SLATE, alignment=TA_CENTER)),
    ]
    cover_table = Table([[cover_content]], colWidths=[170*mm])
    cover_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0),(-1,-1), DARK_BG),
        ("TOPPADDING",(0,0),(-1,-1),0),
        ("BOTTOMPADDING",(0,0),(-1,-1),0),
        ("LEFTPADDING",(0,0),(-1,-1),15),
        ("RIGHTPADDING",(0,0),(-1,-1),15),
    ]))
    story.append(cover_table)
    story.append(PageBreak())
    return story

# ── Table of Contents ─────────────────────────────────────────
def toc_page():
    s = []
    s.append(section_banner("📋 TABLE OF CONTENTS", DARK_BG))
    s.append(spacer(6))
    toc_items = [
        ("PART I — FOUNDATIONS", "", ACCENT_BLUE, True),
        ("01", "How the Web Works", "", False),
        ("02", "HTML — The Structure of Everything", "", False),
        ("03", "CSS — Styling the Web", "", False),
        ("04", "JavaScript — Making the Web Alive", "", False),
        ("05", "Developer Tools & Workflow Essentials", "", False),
        ("", "", "", False),
        ("PART II — FRONTEND DEVELOPMENT", "", ACCENT_CYAN, True),
        ("06", "Choosing Your Frontend Path", "", False),
        ("07", "React (Recommended Path)", "", False),
        ("08", "Vue.js (Alternative Path)", "", False),
        ("09", "Advanced Frontend — Performance, Accessibility & Testing", "", False),
        ("10", "Frontend Build Tools & Ecosystem", "", False),
        ("", "", "", False),
        ("PART III — BACKEND DEVELOPMENT", "", ACCENT_PURP, True),
        ("11", "Choosing Your Backend Path", "", False),
        ("12", "Node.js / Express (Recommended Path)", "", False),
        ("13", "Python / Django or FastAPI (Alternative)", "", False),
        ("14", "Databases — SQL & NoSQL", "", False),
        ("15", "APIs — REST & GraphQL", "", False),
        ("16", "Authentication & Security", "", False),
        ("", "", "", False),
        ("PART IV — FULL STACK INTEGRATION", "", ACCENT_GREEN, True),
        ("17", "DevOps, Deployment & Cloud Basics", "", False),
        ("18", "Full Stack Project Architecture", "", False),
        ("19", "Career Paths & What to Build", "", False),
        ("20", "Learning Timeline & Resources", "", False),
    ]
    for num, title, color, is_header in toc_items:
        if not num and not title:
            s.append(spacer(2))
            continue
        if is_header:
            s.append(spacer(2))
            row = Table([[ Paragraph(f"<b>{num}</b>", ParagraphStyle("toc_part", fontName="Helvetica-Bold", fontSize=10, textColor=WHITE, leading=14)), ]], colWidths=[170*mm])
            row.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1), color),("LEFTPADDING",(0,0),(-1,-1),10),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),10)]))
            s.append(row)
        else:
            row = Table([[ Paragraph(f"<b>{num}</b>", ParagraphStyle("tn", fontName="Helvetica-Bold", fontSize=9, textColor=MID_SLATE, leading=13)), Paragraph(title, ST["toc"]), ]], colWidths=[14*mm, 154*mm])
            row.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),("LEFTPADDING",(0,0),(-1,-1),6),("LINEBELOW",(0,0),(-1,-1),0.3,HexColor("#E2E8F0"))]))
            s.append(row)
    s.append(PageBreak())
    return s

# ── PART I: FOUNDATIONS ──────────────────────────────────────
def part_foundations():
    s = []
    # Part header
    part = Table([[ 
        Paragraph("PART I", ParagraphStyle("ph",fontName="Helvetica-Bold", fontSize=26,textColor=WHITE,leading=30)), 
        Paragraph("THE FOUNDATIONS",ParagraphStyle("ps",fontName="Helvetica-Bold", fontSize=26,textColor=ACCENT_CYAN,leading=30)), 
    ]], colWidths=[40*mm, 128*mm])
    part.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),DARK_BG),("LEFTPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),14),("BOTTOMPADDING",(0,0),(-1,-1),14),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    s.append(part)
    s.append(spacer(4))
    s.append(Paragraph("Every skyscraper starts with a foundation. Before you can build dynamic apps, deploy APIs, or architect cloud systems — you must master the bedrock technologies that power every single website on the internet. This section is non-negotiable.", ST["body"]))
    s.append(spacer(6))

    # 01 — How the Web Works (already in original)
    s.append(section_banner("01 — HOW THE WEB WORKS", ACCENT_BLUE, subtitle="Before you write a single line of code, understand what you're building on"))
    s.append(spacer(4))
    s.append(Paragraph("Why This Matters", ST["h2"]))
    s.append(Paragraph("Understanding how the web works isn't optional background knowledge — it shapes every debugging session, every performance decision, and every architectural choice you will ever make.", ST["body"]))
    s.append(spacer(3))
    concepts = [["Concept","What It Is","Why Developers Need It"],["DNS","Domain Name System — translates domain names to IP addresses","Debug slow page loads"],["HTTP / HTTPS","The protocol browsers use to request and receive web pages","Every API call uses HTTP"],["Request/Response Cycle","How browsers ask servers for resources","Foundation of APIs and forms"],["IP Addresses & Ports","Unique addresses for servers","Essential for deploying apps"],["Browsers & Rendering","How browsers parse HTML/CSS/JS","Understand performance bottlenecks"],["Client vs Server","What runs in browser vs server","Core mental model"]]
    s.append(card_table(concepts, [34*mm, 70*mm, 62*mm]))
    s.append(spacer(4))
    s.append(tip_box("Study HTTP status codes: 200, 301, 401, 403, 404, 500. You will see them weekly."))
    s.append(spacer(6))

    # 02–04 already in original (HTML, CSS, JS)

    # 05 — Developer Tools & Workflow Essentials
    s.append(section_banner("05 — DEVELOPER TOOLS & WORKFLOW ESSENTIALS", ACCENT_GREEN, subtitle="The tools that make you productive and professional"))
    s.append(spacer(4))
    s.append(Paragraph("Why This Matters", ST["h2"]))
    s.append(Paragraph("Professional web development is not just about writing code. It’s about using the right tools to write better code, faster, and with fewer bugs.", ST["body"]))
    s.append(spacer(4))
    devtools_data = [
        skill_row("🖥️", "VS Code + Extensions", "Live Server, Prettier, ESLint, GitLens, Tailwind IntelliSense", ACCENT_GREEN, "Week 1"),
        skill_row("📂", "Git & GitHub", "Commit, branch, PRs, issues, GitHub Pages", ACCENT_GREEN, "Week 1–2"),
        skill_row("🔍", "Chrome DevTools", "Elements, Console, Network, Performance tabs", ACCENT_GREEN, "Week 2"),
        skill_row("📦", "npm / pnpm", "Package manager + scripts", ACCENT_CYAN, "Week 2"),
        skill_row("🧼", "ESLint + Prettier", "Automatic linting & formatting", ACCENT_CYAN, "Week 2"),
        skill_row("⚡", "Vite", "Next-gen frontend tooling (fast HMR)", ACCENT_PURP, "Week 3"),
    ]
    for r in devtools_data: s.append(r)
    s.append(spacer(3))
    s.append(info_box("⭐ <b>Pro tip:</b> A polished dev environment saves you hours every single week. Set it up in the first 7 days."))
    s.append(spacer(10))
    s.append(PageBreak())
    return s

# ── PART II: FRONTEND DEVELOPMENT ──────────────────────────────────────
def part_frontend():
    s = []
    part = Table([[Paragraph("PART II", ParagraphStyle("ph",fontName="Helvetica-Bold", fontSize=26,textColor=WHITE,leading=30)), Paragraph("FRONTEND DEVELOPMENT",ParagraphStyle("ps",fontName="Helvetica-Bold", fontSize=26,textColor=ACCENT_CYAN,leading=30))]], colWidths=[40*mm, 128*mm])
    part.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),DARK_BG),("LEFTPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),14),("BOTTOMPADDING",(0,0),(-1,-1),14),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    s.append(part)
    s.append(spacer(4))
    s.append(Paragraph("Frontend is the face of your application. Master it and you create delightful, fast, accessible user experiences that users love.", ST["body"]))
    s.append(spacer(6))

    s.append(section_banner("06 — CHOOSING YOUR FRONTEND PATH", ACCENT_CYAN, subtitle="React is the recommended default"))
    s.append(spacer(4))
    comparison = [["Framework","Learning Curve","Ecosystem","Job Market","Best For"],["React","Medium","Massive","Highest","Most modern apps"],["Vue.js","Easy","Strong","Very good","Simpler / progressive apps"],["Svelte","Easy","Growing","Rising","Performance-first apps"]]
    s.append(card_table(comparison, [35*mm, 35*mm, 40*mm, 30*mm, 26*mm], header_bg=ACCENT_CYAN))
    s.append(spacer(4))
    s.append(tip_box("Start with React → it has the biggest job market and transfers perfectly to Next.js."))
    s.append(spacer(6))

    s.append(section_banner("07 — REACT (RECOMMENDED PATH)", ACCENT_CYAN, subtitle="The industry standard"))
    s.append(spacer(4))
    react_skills = [
        skill_row("⚛️", "JSX & Components", "Functional components, props, children", ACCENT_CYAN, "Week 4–5"),
        skill_row("🔄", "State & Hooks", "useState, useEffect, custom hooks", ACCENT_CYAN, "Week 5–6"),
        skill_row("🧭", "React Router", "Routes, nested routes, loaders", ACCENT_CYAN, "Week 6"),
        skill_row("🔥", "State Management", "Zustand or Redux Toolkit", ACCENT_PURP, "Week 7"),
        skill_row("📦", "Next.js (App Router)", "Server Components, Server Actions, API routes", ACCENT_GREEN, "Week 8+"),
    ]
    for r in react_skills: s.append(r)
    s.append(spacer(3))
    s.append(green_box("Build: Todo app → Weather dashboard → Full e-commerce store with Next.js"))
    s.append(spacer(6))

    s.append(section_banner("08 — VUE.JS (ALTERNATIVE PATH)", ACCENT_PURP, subtitle="Lightweight & delightful"))
    s.append(spacer(4))
    vue_skills = [skill_row("🟢", "Vue 3 + Composition API", "Reactivity, components, directives", ACCENT_PURP, "Week 4–5"), skill_row("📋", "Pinia", "Modern state management", ACCENT_PURP, "Week 6"), skill_row("🛤️", "Vue Router", "Navigation & guards", ACCENT_PURP, "Week 6")]
    for r in vue_skills: s.append(r)
    s.append(spacer(6))

    s.append(section_banner("09 — ADVANCED FRONTEND", ACCENT_ORG, subtitle="Performance, Accessibility & Testing"))
    s.append(spacer(4))
    advanced = [["Topic","Key Skills","Why It Matters"],["Performance","Lighthouse, code splitting, memo","Core Web Vitals & SEO"],["Accessibility","ARIA, semantic HTML, keyboard nav","Legal compliance + inclusivity"],["Testing","Jest + React Testing Library + Cypress","Ship with confidence"],["TypeScript","Static typing across the stack","Scalable codebases"]]
    s.append(card_table(advanced, [38*mm, 72*mm, 56*mm], header_bg=ACCENT_ORG))
    s.append(spacer(6))

    s.append(section_banner("10 — FRONTEND BUILD TOOLS & ECOSYSTEM", ACCENT_GREEN, subtitle="Tailwind, Vite, and modern stack"))
    s.append(spacer(4))
    s.append(Paragraph("Tailwind CSS, Vite, PostCSS, Storybook, and component libraries are now standard.", ST["body"]))
    s.append(spacer(6))
    s.append(PageBreak())
    return s

# ── PART III: BACKEND DEVELOPMENT ──────────────────────────────────────
def part_backend():
    s = []
    part = Table([[Paragraph("PART III", ParagraphStyle("ph",fontName="Helvetica-Bold", fontSize=26,textColor=WHITE,leading=30)), Paragraph("BACKEND DEVELOPMENT",ParagraphStyle("ps",fontName="Helvetica-Bold", fontSize=26,textColor=ACCENT_PURP,leading=30))]], colWidths=[40*mm, 128*mm])
    part.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),DARK_BG),("LEFTPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),14),("BOTTOMPADDING",(0,0),(-1,-1),14),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    s.append(part)
    s.append(spacer(4))
    s.append(Paragraph("Backend powers the logic, data, and security of your app. Choose Node.js for full-stack JavaScript or Python for rapid development.", ST["body"]))
    s.append(spacer(6))

    s.append(section_banner("11 — CHOOSING YOUR BACKEND PATH", ACCENT_PURP))
    s.append(spacer(4))
    backend_choice = [["Language","Framework","When to Choose"],["Node.js","Express / NestJS","Full-stack JS, real-time apps"],["Python","FastAPI / Django","Rapid APIs, data-heavy apps"]]
    s.append(card_table(backend_choice, [40*mm, 70*mm, 56*mm], header_bg=ACCENT_PURP))
    s.append(spacer(6))

    s.append(section_banner("12 — NODE.JS / EXPRESS (RECOMMENDED)", ACCENT_PURP))
    s.append(spacer(4))
    node_skills = [skill_row("🌐", "Express Basics", "Routing, middleware, controllers", ACCENT_PURP, "Week 9–10"), skill_row("🗄️", "Prisma or Mongoose", "ORM / ODM for databases", ACCENT_PURP, "Week 10"), skill_row("🔌", "REST + Validation", "Zod + Express", ACCENT_GREEN, "Week 11")]
    for r in node_skills: s.append(r)
    s.append(spacer(6))

    s.append(section_banner("13 — PYTHON / FASTAPI (ALTERNATIVE)", ACCENT_GREEN))
    s.append(spacer(4))
    python_skills = [skill_row("🐍", "FastAPI", "Async APIs with automatic Swagger", ACCENT_GREEN, "Week 9–10"), skill_row("🗃️", "SQLAlchemy + Alembic", "Database migrations", ACCENT_GREEN, "Week 10")]
    for r in python_skills: s.append(r)
    s.append(spacer(6))

    s.append(section_banner("14 — DATABASES — SQL & NoSQL", ACCENT_ORG))
    s.append(spacer(4))
    db_table = [["Database","Type","Use Case"],["PostgreSQL","SQL","Most production apps"],["MongoDB","NoSQL","Flexible schemas, rapid prototyping"]]
    s.append(card_table(db_table, [50*mm, 40*mm, 66*mm], header_bg=ACCENT_ORG))
    s.append(spacer(6))

    s.append(section_banner("15 — APIs — REST & GraphQL", ACCENT_CYAN))
    s.append(spacer(4))
    s.append(Paragraph("REST is the default. GraphQL is perfect when clients need flexible data.", ST["body"]))
    s.append(spacer(6))

    s.append(section_banner("16 — AUTHENTICATION & SECURITY", ACCENT_RED))
    s.append(spacer(4))
    auth_skills = [skill_row("🔑", "JWT + Refresh Tokens", "Stateless auth", ACCENT_RED, "Week 12"), skill_row("🛡️", "OAuth2 / NextAuth", "Social login", ACCENT_RED, "Week 12"), skill_row("🔒", "OWASP Top 10", "Rate limiting, CORS, input validation", ACCENT_RED, "Week 13")]
    for r in auth_skills: s.append(r)
    s.append(spacer(6))
    s.append(PageBreak())
    return s

# ── PART IV: FULL STACK INTEGRATION ──────────────────────────────────────
def part_fullstack():
    s = []
    part = Table([[Paragraph("PART IV", ParagraphStyle("ph",fontName="Helvetica-Bold", fontSize=26,textColor=WHITE,leading=30)), Paragraph("FULL STACK INTEGRATION",ParagraphStyle("ps",fontName="Helvetica-Bold", fontSize=26,textColor=ACCENT_GREEN,leading=30))]], colWidths=[40*mm, 128*mm])
    part.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),DARK_BG),("LEFTPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),14),("BOTTOMPADDING",(0,0),(-1,-1),14),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    s.append(part)
    s.append(spacer(4))
    s.append(Paragraph("Now connect everything. Deploy real projects that look and feel production-ready.", ST["body"]))
    s.append(spacer(6))

    s.append(section_banner("17 — DEVOPS, DEPLOYMENT & CLOUD BASICS", ACCENT_GREEN))
    s.append(spacer(4))
    devops = [skill_row("☁️", "Vercel / Railway / Render", "One-click full-stack deploy", ACCENT_GREEN, "Week 14"), skill_row("🐳", "Docker Basics", "Containerize your app", ACCENT_GREEN, "Week 14"), skill_row("📦", "GitHub Actions", "CI/CD pipelines", ACCENT_GREEN, "Week 15")]
    for r in devops: s.append(r)
    s.append(spacer(6))

    s.append(section_banner("18 — FULL STACK PROJECT ARCHITECTURE", ACCENT_BLUE))
    s.append(spacer(4))
    s.append(Paragraph("Monorepo (Turborepo), clean architecture, environment variables, logging, error tracking (Sentry).", ST["body"]))
    s.append(spacer(6))

    s.append(section_banner("19 — CAREER PATHS & WHAT TO BUILD", ACCENT_CYAN))
    s.append(spacer(4))
    projects = [["Project","Skills Demonstrated","Portfolio Value"],["SaaS Dashboard","Full-stack + payments","Very high"],["Social Media Clone","Real-time + auth","High"],["E-commerce Platform","Complex state + DB","High"]]
    s.append(card_table(projects, [50*mm, 60*mm, 46*mm], header_bg=ACCENT_CYAN))
    s.append(spacer(6))

    s.append(section_banner("20 — LEARNING TIMELINE & RESOURCES", ACCENT_PURP))
    s.append(spacer(4))
    timeline = [["Month","Focus","Milestone"],["1–2","Foundations","Static sites + Git"],["3–4","Frontend","React + Tailwind app"],["5–6","Backend","REST API + DB"],["7–8","Full Stack","Deployed SaaS product"],["9+","Advanced","Job-ready portfolio"]]
    s.append(card_table(timeline, [25*mm, 70*mm, 61*mm], header_bg=ACCENT_PURP))
    s.append(spacer(4))
    s.append(info_box("⭐ <b>Free Resources:</b> MDN, freeCodeCamp, The Odin Project, Frontend Masters (trial), YouTube (Fireship, Traversy Media), official docs."))
    s.append(spacer(10))
    return s

# ── BUILD PDF ─────────────────────────────────────────────────
def build_roadmap():
    doc = SimpleDocTemplate(
        "Full_Stack_Web_Developer_Roadmap.pdf",
        pagesize=A4,
        leftMargin=15*mm,
        rightMargin=15*mm,
        topMargin=15*mm,
        bottomMargin=15*mm,
    )
    story = (
        cover_page() +
        toc_page() +
        part_foundations() +
        part_frontend() +
        part_backend() +
        part_fullstack()
    )
    doc.build(story)
    print("✅ PDF generated successfully!")
    print("   File: Full_Stack_Web_Developer_Roadmap.pdf")
    print("   Ready to print or share with your mentees.")

if __name__ == "__main__":
    build_roadmap()