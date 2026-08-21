import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import FileResponse
import os

app = FastAPI()

class ContactForm(BaseModel):
    name: str
    email: str
    message: str

@app.get("/api/stats")
def get_stats():
    return [
        {"value": "6 Mo.", "label": "Design internship experience"},
        {"value": "1", "label": "End-to-end case study shipped"},
        {"value": "100%", "label": "Design fidelity on dev handoff"}
    ]

@app.post("/api/contact")
def handle_contact(form: ContactForm):
    # For now, it prints to your Python terminal so you can see it!
    print(f"New message received from {form.name} ({form.email}): {form.message}")
    
    # Send a success response back to React
    return {"status": "success", "message": "Thank you! Your message has been sent."}

@app.get("/api/resume")
def download_resume():
    # Make sure 'resume.pdf' matches the exact file name you put in your folder
    file_path = "Purva_Agrawal.pdf"
    
    if os.path.exists(file_path):
        return FileResponse(
            path=file_path, 
            filename="Purva_Agrawal.pdf", 
            media_type="application/pdf"
        )
    return {"error": "Resume file not found on server"}