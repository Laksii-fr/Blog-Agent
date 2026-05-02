import logging
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, constr
from BlogAgent import blog_writer  # Assuming blog_writer is in a module named BlogAgent

# Initialize logging
logging.basicConfig(level=logging.INFO)
word_limit = 1000
app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

word_limit = 500

@app.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Allow CORS for local development (adjust origins as needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourtrustedorigin.com"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["GET", "POST"],  # Restrict methods to only what is necessary
    allow_headers=["*"],
)

class ProcessRequest(BaseModel):
    blog_topic: constr(strip_whitespace=True, min_length=1)  # Validate input
    audience: constr(strip_whitespace=True, min_length=1)  # Validate input
    tone: constr(strip_whitespace=True, min_length=1)  # Validate input
    specifications: constr(strip_whitespace=True, min_length=1)  # Validate input

@app.post("/process") 
async def process_input(request: ProcessRequest):
    blog_topic = request.blog_topic
    audience = request.audience
    tone = request.tone
    specifications = request.specifications 

    logging.info("Received request for processing")

    try:
        # Call the blog_writer function
        processed_text = blog_writer(blog_topic, audience, tone, word_limit, specifications)
        logging.info("Processed text generated successfully.")
    except Exception as e:
        logging.error("Error processing request: %s", str(e))
        raise HTTPException(status_code=500, detail="Internal server error")
    
    return {"processed_text": processed_text}