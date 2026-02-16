"""
UI Components Module
Reusable UI components and styling for Streamlit app
"""

import streamlit as st
from config import COLORS, APP_TITLE, APP_ICON, PROJECT_INFO


class UIComponents:
    """Collection of UI components for the application"""
    
    @staticmethod
    def load_custom_css():
        """Load custom CSS styling"""
        st.markdown(f"""
            <style>
            .main-header {{
                font-size: 2.5rem;
                font-weight: 700;
                color: {COLORS['secondary']};
                text-align: center;
                margin-bottom: 1rem;
            }}
            .sub-header {{
                font-size: 1.2rem;
                color: {COLORS['accent']};
                text-align: center;
                margin-bottom: 2rem;
            }}
            .feature-box {{
                background-color: {COLORS['background']};
                padding: 1.5rem;
                border-radius: 10px;
                margin: 1rem 0;
                border-left: 4px solid {COLORS['primary']};
            }}
            .summary-box {{
                background-color: {COLORS['summary_bg']};
                padding: 1.5rem;
                border-radius: 10px;
                margin: 1rem 0;
                border: 2px solid {COLORS['primary']};
            }}
            .voice-recording {{
                background-color: {COLORS['voice_bg']};
                padding: 1rem;
                border-radius: 8px;
                border: 2px dashed {COLORS['error']};
                text-align: center;
                margin: 1rem 0;
            }}
            .stButton>button {{
                background-color: {COLORS['primary']};
                color: white;
                font-weight: 600;
                border-radius: 8px;
                padding: 0.5rem 2rem;
                border: none;
                width: 100%;
            }}
            .stButton>button:hover {{
                background-color: {COLORS['secondary']};
            }}
            .success-message {{
                color: {COLORS['success']};
                font-weight: 600;
            }}
            .error-message {{
                color: {COLORS['error']};
                font-weight: 600;
            }}
            </style>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def render_header():
        """Render application header"""
        st.markdown(
            f'<h1 class="main-header">{APP_ICON} {APP_TITLE}</h1>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<p class="sub-header">Enhanced Version with Voice Input & Output Support</p>',
            unsafe_allow_html=True
        )
    
    @staticmethod
    def render_sidebar():
        """Render sidebar with information and settings"""
        with st.sidebar:
            st.header("📋 About")
            st.markdown("""
            This AI-powered tool helps you understand complex legal documents by:
            - 📄 Extracting text from PDF, DOCX, and TXT files
            - 🎤 Voice input in Tamil & English
            - 🤖 Generating concise summaries using Llama3
            - 🗣️ Providing voice output in Tamil & English
            - ⚡ Processing documents instantly
            """)
            
            st.header("⚙️ Settings")
            language = st.selectbox(
                "Select Language / மொழியைத் தேர்ந்தெடுக்கவும்",
                ["English", "Tamil"],
                help="Choose the language for summary and voice output"
            )
            
            voice_enabled = st.checkbox("🔊 Enable Voice Output", value=True)
            voice_input_enabled = st.checkbox("🎤 Enable Voice Input", value=False)
            
            st.header("ℹ️ Instructions")
            st.markdown("""
            1. Select your preferred language
            2. Choose input method:
               - Upload document
               - Paste text
               - Use voice input
            3. Click 'Generate Summary'
            4. Listen to the summary (if enabled)
            
            **Supported formats:** PDF, DOCX, TXT
            """)
            
            st.header("🎓 Project Info")
            st.info(f"""
            **Developed by:**
            {chr(10).join(f"- {member}" for member in PROJECT_INFO['team'])}
            
            **Guide:** {PROJECT_INFO['guide']}
            **Dept:** {PROJECT_INFO['department']}
            """)
            
            return language, voice_enabled, voice_input_enabled
    
    @staticmethod
    def render_feature_box(content):
        """Render a feature box container"""
        st.markdown('<div class="feature-box">', unsafe_allow_html=True)
        content()
        st.markdown('</div>', unsafe_allow_html=True)
    
    @staticmethod
    def render_summary_box(summary: str):
        """Render summary in styled box"""
        st.markdown('<div class="summary-box">', unsafe_allow_html=True)
        st.markdown(summary)
        st.markdown('</div>', unsafe_allow_html=True)
    
    @staticmethod
    def render_voice_recording_box(content):
        """Render voice recording UI"""
        st.markdown('<div class="voice-recording">', unsafe_allow_html=True)
        content()
        st.markdown('</div>', unsafe_allow_html=True)
    
    @staticmethod
    def render_footer():
        """Render application footer"""
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; color: #64748B; padding: 1rem;'>
            <p>⚖️ Legal Document Summarizer AI - Enhanced Edition | Powered by Ollama Llama3 | Built with Streamlit</p>
            <p style='font-size: 0.9rem;'>⚠️ Disclaimer: This tool provides AI-generated summaries for informational purposes only. 
            Always consult with a qualified legal professional for official legal advice.</p>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_success(message: str):
        """Show success message"""
        st.success(f"✅ {message}")
    
    @staticmethod
    def show_error(message: str):
        """Show error message"""
        st.error(f"❌ {message}")
    
    @staticmethod
    def show_info(message: str):
        """Show info message"""
        st.info(f"ℹ️ {message}")
    
    @staticmethod
    def show_warning(message: str):
        """Show warning message"""
        st.warning(f"⚠️ {message}")
