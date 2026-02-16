"""
FastAPI Backend for Legal Document Summarizer
Handles Ollama communication and document processing
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import requests
import PyPDF2
import docx
import io
from gtts import gTTS
import tempfile
from typing import Optional
import os

app = FastAPI(title="Legal Document Summarizer API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

PROMPTS = {
    "english": """You are a legal document expert. Summarize the following legal document in clear, simple English. Focus on the key points, terms, and conditions that a layperson should understand.

Legal Document:
{text}

Please provide a comprehensive summary that includes:
1. Main purpose of the document
2. Key parties involved
3. Important rights and obligations
4. Critical terms and conditions
5. Any deadlines or important dates
6. Potential risks or liabilities

Make it easy to understand for someone without legal expertise.""",
    
    "tamil": """நீங்கள் ஒரு சட்ட ஆவண நிபுணர். கீழே உள்ள சட்ட ஆவணத்தை தமிழில் சுருக்கமாக்கவும். முக்கியமான புள்ளிகள், விதிமுறைகள் மற்றும் நிபந்தனைகளை தெளிவாக விளக்கவும்.

சட்ட ஆவணம்:
{text}

தயவுசெய்து மேலே உள்ள ஆவணத்தின் விரிவான சுருக்கத்தை தமிழில் வழங்கவும். முக்கியமான சட்ட விதிமுறைகள், உரிமைகள், கடமைகள் மற்றும் நிபந்தனைகளை சேர்க்கவும்."""
}


class SummaryRequest(BaseModel):
    text: str
    language: str = "english"


class SummaryResponse(BaseModel):
    summary: str
    success: bool
    message: Optional[str] = None


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "Legal Document Summarizer API",
        "version": "2.0"
    }


@app.get("/api/health")
async def health_check():
    """Check if Ollama is accessible"""
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        ollama_status = response.status_code == 200
    except:
        ollama_status = False
    
    return {
        "api": "healthy",
        "ollama": "connected" if ollama_status else "disconnected"
    }


@app.post("/api/summarize", response_model=SummaryResponse)
async def summarize_text(request: SummaryRequest):
    """Generate summary from text"""
    try:
        # Get prompt template
        prompt_template = PROMPTS.get(request.language.lower(), PROMPTS["english"])
        prompt = prompt_template.format(text=request.text)
        
        # Call Ollama
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            summary = result.get("response", "No summary generated")
            
            return SummaryResponse(
                summary=summary,
                success=True,
                message="Summary generated successfully"
            )
        else:
            raise HTTPException(
                status_code=500,
                detail=f"Ollama error: {response.status_code}"
            )
    
    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama. Please ensure it's running."
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/extract")
async def extract_text(file: UploadFile = File(...)):
    """Extract text from uploaded document"""
    try:
        content = await file.read()
        file_type = file.filename.split('.')[-1].lower()
        
        text = ""
        
        if file_type == 'pdf':
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        
        elif file_type == 'docx':
            doc = docx.Document(io.BytesIO(content))
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        
        elif file_type == 'txt':
            text = content.decode('utf-8')
        
        else:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type: {file_type}"
            )
        
        return {
            "text": text.strip(),
            "filename": file.filename,
            "length": len(text)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/tts")
async def text_to_speech(text: str = Form(...), language: str = Form("english")):
    """Convert text to speech"""
    try:
        lang_code = "ta" if language.lower() == "tamil" else "en"
        
        tts = gTTS(text=text, lang=lang_code, slow=False)
        
        # Save to temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
        tts.save(temp_file.name)
        
        return FileResponse(
            temp_file.name,
            media_type="audio/mp3",
            filename=f"summary_{language}.mp3"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
