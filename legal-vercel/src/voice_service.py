"""
Voice Service Module
Handles Text-to-Speech and Speech-to-Text operations
"""

from gtts import gTTS
import speech_recognition as sr
import tempfile
from typing import Optional
import streamlit as st
from config import LANGUAGES, TTS_SLOW_MODE, VOICE_TIMEOUT, VOICE_PHRASE_LIMIT


class VoiceService:
    """Service for voice input and output operations"""
    
    @staticmethod
    def text_to_speech(text: str, language: str = "English") -> Optional[str]:
        """
        Convert text to speech audio file
        
        Args:
            text: Text to convert
            language: Language for TTS
            
        Returns:
            Path to generated audio file or None
        """
        try:
            # Get language code
            lang_config = LANGUAGES.get(language, LANGUAGES["English"])
            lang_code = lang_config["tts_code"]
            
            # Generate speech
            tts = gTTS(text=text, lang=lang_code, slow=TTS_SLOW_MODE)
            
            # Save to temporary file
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
            tts.save(temp_file.name)
            
            return temp_file.name
        
        except Exception as e:
            st.error(f"Error generating speech: {str(e)}")
            return None
    
    @staticmethod
    def speech_to_text(language: str = "English") -> Optional[str]:
        """
        Convert speech to text using microphone
        
        Args:
            language: Language for speech recognition
            
        Returns:
            Recognized text or None
        """
        recognizer = sr.Recognizer()
        
        try:
            # Get language code
            lang_config = LANGUAGES.get(language, LANGUAGES["English"])
            voice_code = lang_config["voice_code"]
            
            with sr.Microphone() as source:
                st.info("🎤 Listening... Speak now!")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(
                    source,
                    timeout=VOICE_TIMEOUT,
                    phrase_time_limit=VOICE_PHRASE_LIMIT
                )
            
            st.info("🔄 Processing speech...")
            
            # Recognize speech
            text = recognizer.recognize_google(audio, language=voice_code)
            return text
        
        except sr.UnknownValueError:
            st.error("Could not understand audio. Please try again.")
            return None
        
        except sr.RequestError as e:
            st.error(f"Error with speech recognition service: {e}")
            return None
        
        except sr.WaitTimeoutError:
            st.error("Listening timed out. Please try again.")
            return None
        
        except Exception as e:
            st.error(f"Error: {str(e)}")
            return None
    
    @staticmethod
    def get_audio_player_html(audio_path: str) -> str:
        """
        Generate HTML for audio player
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            HTML string for audio player
        """
        import base64
        
        try:
            with open(audio_path, 'rb') as f:
                audio_bytes = f.read()
            
            audio_base64 = base64.b64encode(audio_bytes).decode()
            
            html = f"""
                <audio controls autoplay style="width: 100%;">
                    <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
                </audio>
            """
            return html
        
        except Exception as e:
            st.error(f"Error creating audio player: {str(e)}")
            return ""
    
    @staticmethod
    def validate_microphone() -> bool:
        """
        Check if microphone is available
        
        Returns:
            True if microphone available, False otherwise
        """
        try:
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                return True
        except:
            return False
