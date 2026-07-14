import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(transcript, reference, similarity, features, score):

    # Create reports folder if it doesn't exist
    os.makedirs("reports", exist_ok=True)

    pdf_path = "reports/VBCUA_Report.pdf"

    doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Title
    story.append(Paragraph("<b>Voice-Based Concept Understanding Analyser (VBCUA)</b>", styles['Title']))
    story.append(Spacer(1, 20))

    # Transcript
    story.append(Paragraph("<b>Student Transcript</b>", styles['Heading2']))
    story.append(Paragraph(transcript, styles['BodyText']))
    story.append(Spacer(1, 15))

    # Reference Concept
    story.append(Paragraph("<b>Reference Concept</b>", styles['Heading2']))
    story.append(Paragraph(reference, styles['BodyText']))
    story.append(Spacer(1, 15))

    # Similarity
    story.append(Paragraph("<b>Semantic Similarity</b>", styles['Heading2']))
    story.append(Paragraph(f"{similarity:.2f}%", styles['BodyText']))
    story.append(Spacer(1, 15))

    # Overall Score
    story.append(Paragraph("<b>Overall Score</b>", styles['Heading2']))
    story.append(Paragraph(f"{score}/100", styles['BodyText']))
    story.append(Spacer(1, 15))

    # Audio Features
    story.append(Paragraph("<b>Audio Features</b>", styles['Heading2']))
    story.append(Paragraph(f"Duration : {features['duration']:.2f} seconds", styles['BodyText']))
    story.append(Paragraph(f"RMS Energy : {float(features['rms']):.4f}", styles['BodyText']))
    story.append(Paragraph(f"Zero Crossing Rate : {float(features['zcr']):.4f}", styles['BodyText']))
    story.append(Spacer(1, 15))

    # AI Feedback
    story.append(Paragraph("<b>AI Feedback</b>", styles['Heading2']))

    if score >= 85:
        feedback = "Excellent conceptual understanding."
    elif score >= 70:
        feedback = "Good understanding. Try adding more details."
    elif score >= 50:
        feedback = "Average understanding. Explain the concept more clearly."
    else:
        feedback = "Needs improvement. Review the concept and explain again."

    story.append(Paragraph(feedback, styles['BodyText']))

    # Generate PDF
    doc.build(story)

    return pdf_path