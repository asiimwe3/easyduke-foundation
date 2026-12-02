#!/usr/bin/env python3
"""Generates the downloadable project proposal PDF from the same content
used by the website, so the two never drift apart."""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak)

import build

NAVY = colors.HexColor("#0b2233")
GREEN = colors.HexColor("#1f7a4d")
GOLD = colors.HexColor("#c9a227")
MUTED = colors.HexColor("#5b6b75")
LIGHT = colors.HexColor("#f2f7f4")

OUT = "proposal/EasyDuke-Foundation-Project-Proposal.pdf"
os.makedirs("proposal", exist_ok=True)

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold",
                    fontSize=22, leading=26, textColor=NAVY, spaceAfter=10)
H2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold",
                    fontSize=13, leading=16, textColor=GREEN, spaceBefore=14, spaceAfter=6)
H3 = ParagraphStyle("H3", parent=styles["Heading3"], fontName="Helvetica-Bold",
                    fontSize=11, leading=14, textColor=NAVY, spaceBefore=8, spaceAfter=4)
BODY = ParagraphStyle("BODY", parent=styles["BodyText"], fontName="Helvetica",
                      fontSize=9.6, leading=14, textColor=colors.HexColor("#22333d"), spaceAfter=6)
SMALL = ParagraphStyle("SMALL", parent=BODY, fontSize=8.4, leading=12, textColor=MUTED)
BULLET = ParagraphStyle("BULLET", parent=BODY, leftIndent=12, bulletIndent=2, spaceAfter=2)
COVER_TITLE = ParagraphStyle("CT", parent=H1, fontSize=30, leading=34, alignment=1)
COVER_SUB = ParagraphStyle("CS", parent=BODY, fontSize=11.5, leading=17,
                           textColor=colors.HexColor("#c9d8e1"), alignment=1)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#dde7e2"))
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 16 * mm, 192 * mm, 16 * mm)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 11 * mm,
                      "EasyDuke Foundation — Project Proposal — Fort Portal, Western Uganda")
    canvas.drawRightString(192 * mm, 11 * mm, "Page %d" % doc.page)
    canvas.restoreState()


def cover(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(GREEN)
    canvas.rect(0, 0, A4[0], 42 * mm, fill=1, stroke=0)
    canvas.setFillColor(GOLD)
    canvas.rect(0, 42 * mm, A4[0], 2.5 * mm, fill=1, stroke=0)
    canvas.restoreState()


def build_pdf():
    doc = BaseDocTemplate(OUT, pagesize=A4,
                          leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=20 * mm, bottomMargin=22 * mm,
                          title="EasyDuke Foundation — Project Proposal",
                          author="EasyDuke Foundation")
    frame_cover = Frame(18 * mm, 30 * mm, A4[0] - 36 * mm, A4[1] - 60 * mm, id="cover")
    frame = Frame(18 * mm, 22 * mm, A4[0] - 36 * mm, A4[1] - 42 * mm, id="body")
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[frame_cover], onPage=cover),
        PageTemplate(id="Body", frames=[frame], onPage=footer),
    ])

    s = []
    # ── cover
    s.append(Spacer(1, 55 * mm))
    s.append(Paragraph("EASYDUKE FOUNDATION", ParagraphStyle(
        "k", parent=COVER_SUB, fontSize=10, textColor=GOLD, spaceAfter=14)))
    s.append(Paragraph("Project Proposal", COVER_TITLE))
    s.append(Spacer(1, 8 * mm))
    s.append(Paragraph("Building Better Communities.<br/>Creating Sustainable Opportunities.",
                       ParagraphStyle("t", parent=COVER_SUB, fontSize=14, leading=21)))
    s.append(Spacer(1, 30 * mm))
    s.append(Paragraph(
        "A community development organisation in Fort Portal, Western Uganda, running six programmes "
        "in education, conservation, youth empowerment, community welfare and sustainable livelihoods.",
        COVER_SUB))
    s.append(Spacer(1, 18 * mm))
    contact = Paragraph(
        f"{build.ADDRESS}<br/>"
        f"{build.PHONE} / {build.PHONE2}<br/>"
        f"{build.EMAIL}",
        ParagraphStyle("c", parent=COVER_SUB, fontSize=10, leading=16))
    s.append(contact)
    s.append(PageBreak())

    # ── about
    s.append(Paragraph("1. About the organisation", H1))
    s.append(Paragraph(
        "EasyDuke Foundation is a community-based development organisation working on the Fort Portal–Kamwenge Road "
        "in Kabarole District, Western Uganda. It grew out of work that was already happening on that road: hiring "
        "vehicles to visitors, guiding people into the Karamaga swamp, and supporting children who needed help to stay "
        "in school.", BODY))
    s.append(Paragraph(
        "The foundation is structured so that trading activities — vehicle hire, the swamp walk and camping gear — earn "
        "income, employ local people, and carry the programmes that do not earn money. This reduces dependence on any "
        "single donor and keeps decisions close to the community the work serves.", BODY))
    s.append(Paragraph("Our approach", H2))
    for t in ["Trading income first: earned income pays wages and funds community programmes.",
              "Local leadership: guides, drivers and staff come from the area.",
              "Verified reporting: figures are published only when records support them.",
              "Protection first: children are not named or photographed for publicity without family agreement."]:
        s.append(Paragraph(t, BULLET, bulletText="•"))

    # ── programmes
    s.append(Paragraph("2. The six programmes", H1))
    s.append(Paragraph(
        "Each programme below states the problem it addresses, its objectives, target beneficiaries, activities and "
        "expected outcomes. Line-item budgets are provided per programme on request, because costs move with the season "
        "and with the number of beneficiaries.", BODY))

    for p in build.PROJECTS:
        s.append(Paragraph(f"{p['num']}. {p['title']}", H2))
        s.append(Paragraph(p["intro"], BODY))
        s.append(Paragraph("Problem addressed", H3))
        s.append(Paragraph(p["problem"], BODY))
        s.append(Paragraph("Objectives", H3))
        for o in p["objectives"]:
            s.append(Paragraph(o, BULLET, bulletText="•"))
        s.append(Paragraph("Target beneficiaries", H3))
        s.append(Paragraph(p["beneficiaries"], BODY))
        s.append(Paragraph("Activities", H3))
        for a in p["activities"]:
            s.append(Paragraph(a, BULLET, bulletText="•"))
        s.append(Paragraph("Expected outcomes", H3))
        for o in p["outcomes"]:
            s.append(Paragraph(o, BULLET, bulletText="•"))
        s.append(Paragraph("Funding categories", H3))
        for f in p["funding"]:
            s.append(Paragraph(f, BULLET, bulletText="•"))
        s.append(Paragraph("Partnership opportunities", H3))
        s.append(Paragraph(p["partnership"], BODY))
        s.append(Spacer(1, 6))

    s.append(PageBreak())

    # ── partnership and transparency
    s.append(Paragraph("3. Ways to partner", H1))
    rows = [
        ["Route", "What it supports"],
        ["International donor partnership", "One or more programmes, with agreed indicators and reporting"],
        ["Grant funding", "A time-bound result: materials for a term, guide training, hives and seedlings"],
        ["Corporate social responsibility", "Company support tied to a visible outcome"],
        ["Development partnership", "Work alongside NGOs, government services, schools and cooperatives"],
        ["Individual sponsorship", "One child's materials and fees, with updates and no public naming"],
        ["Project investment", "Commercial investment in a trading activity, agreed separately in writing"],
    ]
    t = Table(rows, colWidths=[62 * mm, 112 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.6),
        ("LEADING", (0, 0), (-1, -1), 12),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#dde7e2")),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    s.append(t)
    s.append(Spacer(1, 6))
    s.append(Paragraph(
        "Charitable donations and grants carry no financial return and are reported against the programme they were "
        "given for. Commercial investment is negotiated separately and is never described as a donation.", SMALL))

    s.append(Paragraph("4. Transparency", H1))
    s.append(Paragraph(
        "EasyDuke Foundation is a young organisation and is documenting its formal structures. This proposal does not "
        "claim a registration number, audited accounts, board composition or partnership that does not yet exist. Where a "
        "document is not ready, that is stated plainly rather than filled with an estimate.", BODY))
    s.append(Paragraph("What exists today", H3))
    for t2 in ["Six operating programmes on one site, run by a local team.",
               "Trading activities that generate income and employment.",
               "Records kept at the point of delivery for children supported, farmers trained and activities run.",
               "A published commitment not to name or photograph children for publicity without family agreement."]:
        s.append(Paragraph(t2, BULLET, bulletText="•"))
    s.append(Paragraph("What is being formalised", H3))
    for t2 in ["Registration documentation and governance structure.",
               "Written safeguarding and anti-fraud policies.",
               "Annual and financial reporting for a full period.",
               "A verified impact baseline for publication."]:
        s.append(Paragraph(t2, BULLET, bulletText="•"))

    s.append(Paragraph("5. Contact", H1))
    s.append(Paragraph(
        f"EasyDuke Foundation<br/>{build.ADDRESS}<br/>"
        f"Phone and WhatsApp: {build.PHONE} / {build.PHONE2}<br/>"
        f"Email: {build.EMAIL}<br/>"
        f"Website: {build.BASE}/", BODY))
    s.append(Spacer(1, 4))
    s.append(Paragraph(
        "This proposal was generated from the organisation's own published content. Figures, budgets and registration "
        "details are supplied separately once verified.", SMALL))

    doc.build(s)
    size = os.path.getsize(OUT) / 1024
    print(f"wrote {OUT} ({size:.0f} KB)")


if __name__ == "__main__":
    build_pdf()
