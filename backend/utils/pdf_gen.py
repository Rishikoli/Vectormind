from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
import io
from datetime import datetime

def generate_scientific_pdf(data_dict: dict) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=LETTER)
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'AcademicTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=20,
        textColor=colors.hexColor("#003366")
    )
    
    header_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontSize=14,
        spaceBefore=15,
        spaceAfter=10,
        borderPadding=5,
        backColor=colors.hexColor("#f0f4f8")
    )

    elements = []

    # Title & Metadata
    elements.append(Paragraph("VectorMind Intelligence Report", title_style))
    elements.append(Paragraph(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Italic']))
    elements.append(Paragraph(f"Session ID: {data_dict.get('session_id')}", styles['Normal']))
    elements.append(Spacer(1, 20))

    # Query
    elements.append(Paragraph("RESEARCH QUERY", header_style))
    elements.append(Paragraph(data_dict.get('query', ''), styles['Normal']))
    elements.append(Spacer(1, 10))

    # Assumptions Table
    elements.append(Paragraph("LOGICAL ASSUMPTIONS", header_style))
    assumptions = data_dict.get('assumptions', [])
    if assumptions:
        table_data = [["ID", "Assumption", "Category", "Impact"]]
        for a in assumptions:
            table_data.append([a.id, a.text, a.category, a.impact])
        
        t = Table(table_data, colWidths=[30, 300, 80, 50])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        elements.append(t)
    elements.append(Spacer(1, 20))

    # Final Answer
    elements.append(Paragraph("SCIENTIFIC CONCLUSION", header_style))
    # Clean LaTeX for PDF (simplified)
    answer = data_dict.get('final_answer', '').replace('$', '')
    elements.append(Paragraph(answer, styles['Normal']))
    
    # Grounding
    elements.append(Spacer(1, 20))
    elements.append(Paragraph("BIBLIOGRAPHIC GROUNDING", header_style))
    citations = data_dict.get('citations', [])
    for cite in citations:
        elements.append(Paragraph(f"<b>{cite.title}</b>", styles['Normal']))
        elements.append(Paragraph(cite.source_url if cite.source_url else "N/A", styles['Italic']))
        elements.append(Spacer(1, 5))

    doc.build(elements)
    return buffer.getvalue()
