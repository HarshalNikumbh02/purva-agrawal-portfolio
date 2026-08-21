from fastapi import FastAPI
from pydantic import BaseModel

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