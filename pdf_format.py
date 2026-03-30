from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO

def generate_pdf(report_text, topic):
    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()
    content = []

    # Title
    content.append(Paragraph(f"<b>{topic}</b>", styles["Title"]))
    content.append(Spacer(1, 20))

    # Body
    for line in report_text.split("\n"):
        if line.strip():
            content.append(Paragraph(line, styles["BodyText"]))
            content.append(Spacer(1, 10))

    doc.build(content)
    buffer.seek(0)

    return buffer