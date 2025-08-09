import os
import PyPDF2
from openai import OpenAI
from reportlab.pdfgen import canvas

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def read_pdf(file_path):
    text = ""
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text()
    return text

def summarize_text(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Summarize this document in bullet points."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content

def save_summary_to_pdf(summary, output_path):
    c = canvas.Canvas(output_path)
    text_object = c.beginText(40, 800)
    for line in summary.split("\n"):
        text_object.textLine(line)
    c.drawText(text_object)
    c.save()

if __name__ == "__main__":
    file_path = input("Enter PDF file path: ")
    text = read_pdf(file_path)
    summary = summarize_text(text[:3000])  # Limit tokens
    save_summary_to_pdf(summary, "summary.pdf")
    print("Summary saved to summary.pdf")
