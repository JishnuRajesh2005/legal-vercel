# 📚 Legal Document Summarizer AI - Modular Version

A clean, modular refactoring of the Legal Document Summarizer with separated concerns and improved maintainability.

## 🏗️ Project Structure

```
legal-ai-modular/
│
├── main.py                 # Main application entry point
├── config.py              # Configuration and settings
├── document_processor.py  # Document extraction logic
├── ai_service.py          # Ollama/Llama3 integration
├── voice_service.py       # TTS and STT functionality
├── ui_components.py       # Streamlit UI components
└── requirements.txt       # Python dependencies
```

## ✨ Improvements Over Original

### Modular Architecture
- **Separation of Concerns**: Each module handles a specific responsibility
- **Easy Maintenance**: Update one module without touching others
- **Reusable Components**: Import and use components in other projects
- **Better Testing**: Test each module independently

### Code Quality
- **Type Hints**: Better IDE support and error catching
- **Docstrings**: Comprehensive documentation for all functions
- **Error Handling**: Centralized error management
- **Clean Imports**: No circular dependencies

### Scalability
- **Easy to Extend**: Add new file formats easily
- **Plugin System**: Add new AI models without changing core
- **Configuration**: All settings in one place
- **Service Pattern**: Services can be swapped or mocked

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start Ollama
```bash
ollama serve
ollama pull llama3
```

### 3. Run Application
```bash
streamlit run main.py
```

## 📖 Module Guide

### config.py
Central configuration for all settings:
- API endpoints and models
- Language configurations
- UI colors and themes
- Prompt templates
- File limits and constraints

```python
from config import OLLAMA_MODEL, LANGUAGES, COLORS

# Use configuration
model = OLLAMA_MODEL  # "llama3"
tamil_code = LANGUAGES["Tamil"]["tts_code"]
```

### document_processor.py
Handles all document operations:
- Extract text from PDF, DOCX, TXT
- Validate document content
- Process uploaded files

```python
from document_processor import DocumentProcessor

processor = DocumentProcessor()
text = processor.process_file(uploaded_file)
```

### ai_service.py
Manages AI model interactions:
- Connect to Ollama
- Generate summaries
- Streaming responses
- Format output

```python
from ai_service import AIService

ai = AIService()
summary = ai.generate_summary(text, language="English")
```

### voice_service.py
Voice input/output operations:
- Text-to-speech conversion
- Speech-to-text recording
- Audio file management
- Microphone validation

```python
from voice_service import VoiceService

voice = VoiceService()
audio_path = voice.text_to_speech(text, language="Tamil")
```

### ui_components.py
Reusable UI components:
- Custom CSS styling
- Header and footer
- Sidebar components
- Styled containers
- Message helpers

```python
from ui_components import UIComponents

ui = UIComponents()
ui.load_custom_css()
ui.render_header()
ui.show_success("Operation successful!")
```

### main.py
Application orchestration:
- Initialize all services
- Handle user interactions
- Coordinate between modules
- Manage application state

## 🎨 Customization

### Change AI Model
Edit `config.py`:
```python
OLLAMA_MODEL = "mistral"  # or any other model
```

### Modify Prompts
Edit `config.py` PROMPTS dictionary:
```python
PROMPTS = {
    "English": "Your custom prompt here...",
    "Tamil": "உங்கள் தனிப்பயன் prompt..."
}
```

### Update UI Colors
Edit `config.py` COLORS dictionary:
```python
COLORS = {
    "primary": "#YOUR_COLOR",
    "secondary": "#YOUR_COLOR",
    # ...
}
```

### Add New Language
1. Add to `config.py`:
```python
LANGUAGES = {
    # ...
    "Hindi": {
        "code": "hi",
        "voice_code": "hi-IN",
        "tts_code": "hi"
    }
}
```

2. Add prompt in `config.py`:
```python
PROMPTS["Hindi"] = "आपका prompt यहाँ..."
```

3. Update UI selector in `ui_components.py`

### Add New File Format
Extend `document_processor.py`:
```python
@staticmethod
def extract_from_xlsx(file):
    # Your extraction logic
    return text

# Add to process_file method
processors = {
    # ...
    'xlsx': cls.extract_from_xlsx
}
```

## 🧪 Testing

### Test Individual Modules
```python
# Test document processor
from document_processor import DocumentProcessor

processor = DocumentProcessor()
text = processor.extract_from_pdf(sample_pdf)
assert processor.validate_text(text)

# Test AI service
from ai_service import AIService

ai = AIService()
assert ai.check_connection()
summary = ai.generate_summary("Test document")
```

### Integration Testing
```bash
# Run the app and test workflow:
1. Upload sample document
2. Verify text extraction
3. Generate summary
4. Check voice output
5. Test downloads
```

## 🔧 Troubleshooting

### Import Errors
Ensure all modules are in the same directory:
```bash
ls -la
# Should show all .py files
```

### Ollama Connection Issues
Check config and service:
```python
from config import OLLAMA_BASE_URL
from ai_service import AIService

ai = AIService()
print(ai.check_connection())  # Should be True
```

### Voice Not Working
Check dependencies:
```bash
pip install --upgrade gTTS SpeechRecognition
```

## 📊 Performance Tips

1. **Lazy Loading**: Modules load only when needed
2. **Caching**: Use `@st.cache_data` for expensive operations
3. **Async Processing**: Consider async for file uploads
4. **Resource Management**: Clean up temp files

## 🚀 Deployment

This modular version is perfect for:
- **Containerization**: Each module can be a microservice
- **Cloud Deployment**: Easy to deploy on any platform
- **CI/CD**: Modules can be tested independently
- **Scaling**: Services can be scaled separately

## 📝 Best Practices

1. **Always import from modules**:
   ```python
   from document_processor import DocumentProcessor
   # Not: from main import DocumentProcessor
   ```

2. **Use configuration**:
   ```python
   from config import OLLAMA_MODEL
   # Not: hardcoded "llama3"
   ```

3. **Handle errors gracefully**:
   ```python
   try:
       result = service.process()
   except Exception as e:
       ui.show_error(str(e))
   ```

4. **Keep modules focused**:
   - One responsibility per module
   - Small, testable functions
   - Clear interfaces

## 🎓 Learning Path

1. Start with `config.py` - understand settings
2. Study `document_processor.py` - simple, clear logic
3. Explore `ai_service.py` - API integration
4. Review `ui_components.py` - Streamlit patterns
5. Understand `main.py` - orchestration

## 🤝 Contributing

To add features:

1. Identify the correct module
2. Add your functionality
3. Update configuration if needed
4. Test in isolation
5. Integrate with main.py

## 📚 Further Reading

- [Streamlit Documentation](https://docs.streamlit.io)
- [Ollama API Guide](https://ollama.ai/docs)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)
- [Clean Code Principles](https://clean-code-developer.com/)

---

**This modular version is production-ready and maintainable!** 🎉
