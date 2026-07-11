from reportlab.pdfgen import canvas
import os

def create_pdf(cert_id, name, course, college):

    os.makedirs("certificates", exist_ok=True)

    filename = f"certificates/{cert_id}.pdf"

    c = canvas.Canvas(filename)

    c.setFont("Helvetica-Bold",22)
    c.drawString(120,750,"CERTIFICATE OF COMPLETION")

    c.setFont("Helvetica",16)
    c.drawString(100,680,f"Student : {name}")
    c.drawString(100,650,f"Course : {course}")
    c.drawString(100,620,f"College : {college}")
    c.drawString(100,590,f"Certificate ID : {cert_id}")

    c.save()

    return filename