from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os, smtplib, uvicorn

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows requests from any frontend port/IP
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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
    # USE YOUR ACTUAL GMAIL HERE
    sender_email = "purvaagrawal48@gmail.com" 
    
    # USE THE 16-CHARACTER APP PASSWORD YOU JUST GENERATED
    sender_password = "zgkkphcmqkkeltrs" 
    
    receiver_email = "purvaagrawal48@gmail.com"

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = f"New Portfolio Message from {form.name}"

    body = f"Name: {form.name}\nEmail: {form.email}\n\nMessage:\n{form.message}"
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        # Login using your email and the App Password
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        return {"status": "success", "message": "Thank you! Your message has been emailed to Purva."}
    except Exception as e:
        print(f"SMTP Error: {e}")
        return {"status": "error", "message": "Failed to send email."}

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