"""
Configuration settings for Legal Document Summarizer AI
"""

# ============================================================
# API SETTINGS
# ============================================================
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3"
REQUEST_TIMEOUT = 120

# ============================================================
# LANGUAGE SETTINGS
# ============================================================
LANGUAGES = {
    "English": {
        "code": "en",
        "voice_code": "en-IN",
        "tts_code": "en"
    },
    "Tamil": {
        "code": "ta",
        "voice_code": "ta-IN",
        "tts_code": "ta"
    }
}

DEFAULT_LANGUAGE = "English"

# ============================================================
# DOCUMENT SETTINGS
# ============================================================
SUPPORTED_FILE_TYPES = ['pdf', 'docx', 'txt']
MAX_FILE_SIZE_MB = 10
MIN_INPUT_LENGTH = 50
MAX_INPUT_LENGTH = 50000

# ============================================================
# VOICE SETTINGS
# ============================================================
TTS_SLOW_MODE = False
VOICE_TIMEOUT = 10
VOICE_PHRASE_LIMIT = 30

# ============================================================
# UI SETTINGS
# ============================================================
APP_TITLE = "Legal Document Summarizer AI"
APP_ICON = "⚖️"
PAGE_LAYOUT = "wide"

# Theme colors
COLORS = {
    "primary": "#3B82F6",
    "secondary": "#1E3A8A",
    "accent": "#64748B",
    "success": "#10B981",
    "warning": "#F59E0B",
    "error": "#EF4444",
    "background": "#F1F5F9",
    "summary_bg": "#EFF6FF",
    "voice_bg": "#FEF2F2"
}

# ============================================================
# PROMPTS
# ============================================================
PROMPTS = {
    "English": """You are a legal document expert. Summarize the following legal document in clear, simple English. Focus on the key points, terms, and conditions that a layperson should understand.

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
    
    "Tamil": """நீங்கள் ஒரு சட்ட ஆவண நிபுணர். கீழே உள்ள சட்ட ஆவணத்தை தமிழில் சுருக்கமாக்கவும். முக்கியமான புள்ளிகள், விதிமுறைகள் மற்றும் நிபந்தனைகளை தெளிவாக விளக்கவும்.

சட்ட ஆவணம்:
{text}

தயவுசெய்து மேலே உள்ள ஆவணத்தின் விரிவான சுருக்கத்தை தமிழில் வழங்கவும். முக்கியமான சட்ட விதிமுறைகள், உரிமைகள், கடமைகள் மற்றும் நிபந்தனைகளை சேர்க்கவும்."""
}

# ============================================================
# PROJECT INFO
# ============================================================
PROJECT_INFO = {
    "team": [
        "Riordan Joe M",
        "Jishnu R",
        "Vyomesh B",
        "George M"
    ],
    "guide": "Dr. Papitha Christobel",
    "department": "III BCA DS B"
}
