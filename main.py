
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import uuid, os

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate")
def generate(industry: str = Form(...)):
    styles = getSampleStyleSheet()
    filename = f"{industry}_{uuid.uuid4().hex[:6]}.pdf"
    path = os.path.join("outputs", filename)
    os.makedirs("outputs", exist_ok=True)
    doc = SimpleDocTemplate(path, pagesize=A4)
    story = [Paragraph(f"산업명: {industry}", styles["Title"])]
    doc.build(story)
    return FileResponse(path, filename=filename)
