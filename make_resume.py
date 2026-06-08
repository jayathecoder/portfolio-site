#!/usr/bin/env python3
"""Generate a clean, ATS-friendly resume PDF for Jaya Vishwakarma."""
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

PRIMARY = HexColor("#4b2fd6")
DARK = HexColor("#0d1426")
GREY = HexColor("#44506b")

doc = SimpleDocTemplate(
    "assets/resume.pdf", pagesize=LETTER,
    leftMargin=0.6 * inch, rightMargin=0.6 * inch,
    topMargin=0.5 * inch, bottomMargin=0.5 * inch,
    title="Jaya Vishwakarma — Resume", author="Jaya Vishwakarma",
)

ss = getSampleStyleSheet()
name = ParagraphStyle("name", parent=ss["Title"], fontName="Helvetica-Bold",
                      fontSize=22, textColor=DARK, spaceAfter=2, alignment=TA_CENTER)
contact = ParagraphStyle("contact", parent=ss["Normal"], fontSize=9.5,
                         textColor=GREY, alignment=TA_CENTER, spaceAfter=2)
sec = ParagraphStyle("sec", parent=ss["Heading2"], fontName="Helvetica-Bold",
                     fontSize=11.5, textColor=PRIMARY, spaceBefore=10, spaceAfter=2)
role = ParagraphStyle("role", parent=ss["Normal"], fontName="Helvetica-Bold",
                      fontSize=10.5, textColor=DARK, spaceAfter=0)
meta = ParagraphStyle("meta", parent=ss["Normal"], fontSize=9, textColor=GREY)
body = ParagraphStyle("body", parent=ss["Normal"], fontSize=9.5, textColor=DARK, leading=13)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=2)

def rule():
    return HRFlowable(width="100%", thickness=0.8, color=HexColor("#d6dbe8"), spaceBefore=2, spaceAfter=5)

def header_row(left, right):
    t = Table([[Paragraph(left, role), Paragraph(right, ParagraphStyle("r", parent=meta, alignment=2))]],
              colWidths=[4.7 * inch, 2.6 * inch])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    return t

def bullets(items):
    return ListFlowable(
        [ListItem(Paragraph(x, bullet), leftIndent=12, value="•") for x in items],
        bulletType="bullet", start="•", bulletColor=PRIMARY, bulletFontSize=8,
        spaceBefore=1, spaceAfter=2,
    )

E = []
E.append(Paragraph("Jaya Vishwakarma", name))
E.append(Paragraph(
    'Pune, India &nbsp;|&nbsp; jayas9239@gmail.com &nbsp;|&nbsp; +91 63063 93453 &nbsp;|&nbsp; '
    '<a href="https://linkedin.com/in/jaya-vishwakarma-774b29216" color="#4b2fd6">LinkedIn</a> &nbsp;|&nbsp; '
    '<a href="https://leetcode.com/jayathecoder" color="#4b2fd6">LeetCode</a>', contact))
E.append(Spacer(1, 6))

E.append(Paragraph("PROFILE", sec)); E.append(rule())
E.append(Paragraph(
    "Software Engineer with <b>3 years</b> of experience building and optimizing backend systems, "
    "enterprise applications, and reporting platforms. Experienced in <b>Java, C++, TypeScript, "
    "PostgreSQL</b> and <b>distributed systems</b>, with expertise in performance optimization, "
    "debugging complex production issues, and designing scalable APIs. Strong foundation in "
    "<b>data structures, system design</b>, and software-engineering best practices.", body))

E.append(Paragraph("EXPERIENCE", sec)); E.append(rule())
E.append(header_row("Software Developer — IBM Software Labs (ISL)", "May 2025 – Present"))
E.append(Paragraph("Lucknow, India", meta))
E.append(bullets([
    "Optimized backend request-processing workflows in IBM Cognos Analytics, reducing <b>prompt execution latency by 60%</b> and improving responsiveness for enterprise reporting workloads.",
    "Resolved critical <b>PDF export defects</b> by debugging multilingual font rendering, character encoding, and text-layout issues within a large-scale <b>C++ reporting engine</b>.",
    "Investigated and delivered fixes for complex reporting issues, including conditional chart-rendering defects and report-execution failures impacting enterprise customers.",
    "Performed deep code-level debugging and root-cause analysis across reporting, rendering, and export services, collaborating with global engineering teams.",
]))
E.append(Spacer(1, 4))
E.append(header_row("Systems Engineer, Backend Engineering — Tata Consultancy Services (TCS)", "Oct 2023 – Apr 2025"))
E.append(Paragraph("Delhi, India", meta))
E.append(bullets([
    "Developed scalable backend services using <b>Node.js, TypeScript</b> and <b>PostgreSQL</b> for workforce-management applications (overtime requests, scheduling, time-off, shift swaps).",
    "Designed and maintained <b>REST APIs</b> and workflow automation supporting <b>10,000+ scheduling requests</b> across enterprise workflows.",
    "Implemented secure authentication and authorization using <b>Azure AD, OAuth 2.0</b> and <b>RBAC</b>.",
    "Diagnosed and resolved production issues via root-cause analysis, log investigation, and database performance tuning.",
]))

E.append(Paragraph("TECHNICAL SKILLS", sec)); E.append(rule())
for label, items in [
    ("Languages", "Java, C++, TypeScript, JavaScript"),
    ("Core CS", "Data Structures & Algorithms, OOD, Design Patterns, Multithreading"),
    ("Backend", "Spring Boot, Hibernate, JPA, REST APIs, Microservices"),
    ("Databases", "PostgreSQL, MySQL, SQL, Query Optimization"),
    ("Cloud & DevOps", "AWS, GCP, Docker, Kubernetes, Jenkins, Linux"),
    ("Practices", "System Design, Distributed Systems, Performance Optimization, Debugging, Unit Testing"),
]:
    E.append(Paragraph(f"<b>{label}:</b> {items}", body))

E.append(Paragraph("PROJECTS", sec)); E.append(rule())
E.append(Paragraph("<b>Order Management System</b> — Java, Spring Boot, PostgreSQL, Docker", role))
E.append(bullets([
    "Developed backend APIs for managing orders, inventory, and payment workflows using Java, Spring Boot, and PostgreSQL.",
    "Implemented CRUD operations, request validation, exception handling, and database persistence using Spring Data JPA.",
    "Containerized the application using Docker and followed layered-architecture principles to improve maintainability.",
]))

E.append(Paragraph("EDUCATION", sec)); E.append(rule())
E.append(header_row("B.Tech, Computer Science & Engineering — APJ Abdul Kalam Technical University", "Aug 2019 – Jul 2023"))
E.append(Paragraph("Lucknow &nbsp;|&nbsp; CGPA: 9.2", meta))

E.append(Paragraph("ACHIEVEMENTS", sec)); E.append(rule())
E.append(bullets(["<b>Academic Excellence Award</b> — Top rank in the Computer Science Engineering Department."]))

doc.build(E)
print("Wrote assets/resume.pdf")
