import os
import json
from datetime import date
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from config import DOWNLOAD_DIR, MAX_TABLE_WIDTH

def save_json(blocks, court_name):
    structured = []
    for b in blocks:
        if b["type"] == "heading":
            structured.append({"section": b["text"], "rows":[]})
        elif b["type"] == "table":
            if not structured:
                structured.append({"section": "Main", "rows":[]})
            header = b["rows"][0] if len(b["rows"])>0 else []
            for row in b["rows"][1:]:
                if header and len(header)==len(row):
                    obj = { header[i]: row[i] for i in range(len(header)) }
                    structured[-1]["rows"].append(obj)
                else:
                    structured[-1]["rows"].append(row)
    json_path = os.path.join(DOWNLOAD_DIR, f"CauseList_{court_name}_{date.today().strftime('%Y%m%d')}.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(structured, f, indent=2, ensure_ascii=False)
    print("Saved JSON:", json_path)

def create_table(rows):
    styles = getSampleStyleSheet()
    num_cols = len(rows[0])

    
    max_chars = [max(len(str(row[i])) for row in rows) for i in range(num_cols)]
    total_chars = sum(max_chars)

    
    col_widths = [MAX_TABLE_WIDTH * (c / total_chars) for c in max_chars]

    
    rows_wrapped = []
    for row in rows:
        new_row = [Paragraph(str(cell), styles['Normal']) for cell in row]
        rows_wrapped.append(new_row)

    t = Table(rows_wrapped, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ('GRID', (0,0), (-1,-1), 0.5, colors.black),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('ALIGN', (0,0), (-1,-1), 'LEFT')
    ]))
    return t

def save_pdf(blocks, court_name):
    pdf_filename = os.path.join(DOWNLOAD_DIR, f"CauseList_{court_name}_{date.today().strftime('%Y%m%d')}.pdf")
    doc = SimpleDocTemplate(pdf_filename, pagesize=(595,842)) # A4 in points
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph(f"Cause List - {court_name} - {date.today().strftime('%d-%m-%Y')}", styles['Title']))
    story.append(Spacer(1, 12))

    for b in blocks:
        if b["type"] == "heading":
            story.append(Paragraph(b["text"], styles['Heading2']))
            story.append(Spacer(1, 6))
        elif b["type"] == 'table':
            t = create_table(b["rows"])
            story.append(t)
            story.append(Spacer(1,12))

    doc.build(story)
    print("PDF saved:", pdf_filename)
