# app/backend/utils/sample_pdf_generator.py

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def create_sample_pdf(
    file_path="sample_pdf_files/Physics_Math_Biology_Chemistry.pdf",
):
    file_path = Path(file_path)

    # Create PDF
    c = canvas.Canvas(str(file_path), pagesize=A4)
    width, height = A4

    # Data for 4 subjects
    pages = [
        {
            "title": "Physics Basics: Newton's Laws",
            "content": """1. Newton's First Law (Law of Inertia):
An object at rest stays at rest, and an object in motion stays in motion unless acted upon by a force.

2. Newton's Second Law (F = ma):
The force on an object is equal to its mass times its acceleration.

3. Newton's Third Law:
For every action, there is an equal and opposite reaction.

Symbols: ≠, √, ±""",
        },
        {
            "title": "Mathematics: Basic Algebra",
            "content": """1. Linear Equations:
An equation of the form ax + b = 0, where a ≠ 0.

2. Quadratic Equations:
Equations of the form ax^2 + bx + c = 0, solved using:
x = (-b ± √(b² - 4ac)) / 2a

3. Factorization:
Expressing a polynomial as a product of its factors.""",
        },
        {
            "title": "Biology: Human Anatomy",
            "content": """1. Circulatory System:
Composed of the heart, blood, and blood vessels. It transports nutrients and oxygen.

2. Respiratory System:
Includes the lungs and airways; responsible for gas exchange.

3. Nervous System:
Controls body functions through neurons and the brain.""",
        },
        {
            "title": "Chemistry: States of Matter",
            "content": """1. Solid:
Particles are closely packed, have definite shape and volume.

2. Liquid:
Particles are less tightly packed, take the shape of the container, definite volume.

3. Gas:
Particles move freely, no fixed shape or volume.

4. Plasma:
Ionized gas, found in stars and lightning.""",
        },
    ]

    # Add pages
    for page_data in pages:
        c.showPage()
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, height - 50, page_data["title"])

        c.setFont("Helvetica", 12)
        text_object = c.beginText(50, height - 80)
        for line in page_data["content"].split("\n"):
            text_object.textLine(line)
        c.drawText(text_object)

    c.save()
    return file_path
