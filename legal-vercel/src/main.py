"""
Legal Document Summarizer AI - Enhanced Modular Version
Main Application File
"""

import streamlit as st
import os
from document_processor import DocumentProcessor
from ai_service import AIService
from voice_service import VoiceService
from ui_components import UIComponents
from config import (
    APP_TITLE, APP_ICON, PAGE_LAYOUT,
    MIN_INPUT_LENGTH, SUPPORTED_FILE_TYPES
)

# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=PAGE_LAYOUT,
    initial_sidebar_state="expanded"
)

# Initialize services
doc_processor = DocumentProcessor()
ai_service = AIService()
voice_service = VoiceService()
ui = UIComponents()

# Initialize session state
if 'summary' not in st.session_state:
    st.session_state.summary = ""
if 'audio_file' not in st.session_state:
    st.session_state.audio_file = None
if 'voice_text' not in st.session_state:
    st.session_state.voice_text = ""


def handle_file_upload(uploaded_file):
    """Handle document file upload"""
    if not uploaded_file:
        return None
    
    with st.spinner(f"Reading {uploaded_file.name.split('.')[-1].upper()} file..."):
        document_text = doc_processor.process_file(uploaded_file)
    
    if document_text:
        ui.show_success(f"File loaded successfully! ({len(document_text)} characters)")
        with st.expander("📄 View extracted text"):
            st.text_area("Document content:", document_text, height=200, disabled=True)
    
    return document_text


def handle_voice_input(language):
    """Handle voice input recording"""
    st.markdown("### 🎤 Voice Input")
    st.markdown(f"**Language:** {language}")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        if st.button("🎙️ Start Recording", key="record", use_container_width=True):
            with st.spinner("Recording..."):
                voice_text = voice_service.speech_to_text(language)
                if voice_text:
                    st.session_state.voice_text = voice_text
                    ui.show_success("Voice recorded successfully!")
    
    with col_b:
        if st.button("🗑️ Clear Voice Text", key="clear_voice", use_container_width=True):
            st.session_state.voice_text = ""
    
    if st.session_state.voice_text:
        st.info("📝 Recognized Text:")
        return st.text_area(
            "Edit if needed:",
            value=st.session_state.voice_text,
            height=200
        )
    else:
        st.warning("⚠️ Click 'Start Recording' to input text via voice")
        return None


def generate_summary(document_text, language, voice_enabled):
    """Generate summary from document text"""
    if not document_text or len(document_text.strip()) < MIN_INPUT_LENGTH:
        ui.show_warning(f"Please provide a legal document with at least {MIN_INPUT_LENGTH} characters.")
        return
    
    with st.spinner(f"Generating summary in {language}... This may take a moment..."):
        summary = ai_service.generate_summary(document_text, language)
        summary = ai_service.format_summary(summary)
        st.session_state.summary = summary
        
        # Generate voice if enabled and summary is valid
        if voice_enabled and not summary.startswith("Error"):
            with st.spinner("Generating voice output..."):
                audio_file = voice_service.text_to_speech(summary, language)
                st.session_state.audio_file = audio_file


def render_input_section(language, voice_input_enabled):
    """Render document input section"""
    st.subheader("📤 Input Method")
    
    input_method = st.radio(
        "Choose input method:",
        ["Upload Document", "Paste Text", "Voice Input"],
        horizontal=True
    )
    
    document_text = ""
    
    if input_method == "Upload Document":
        uploaded_file = st.file_uploader(
            "Upload your legal document",
            type=SUPPORTED_FILE_TYPES,
            help=f"Upload {', '.join(SUPPORTED_FILE_TYPES).upper()} files"
        )
        document_text = handle_file_upload(uploaded_file)
    
    elif input_method == "Paste Text":
        document_text = st.text_area(
            "Paste your legal document here:",
            height=300,
            placeholder="Enter or paste the legal document text here..."
        )
    
    else:  # Voice Input
        ui.render_voice_recording_box(
            lambda: handle_voice_input(language)
        )
        document_text = st.session_state.voice_text
    
    return document_text


def render_output_section(language, voice_enabled):
    """Render summary output section"""
    st.subheader("📝 Summary Output")
    
    if st.session_state.summary:
        ui.render_summary_box(st.session_state.summary)
        
        # Voice output
        if voice_enabled and st.session_state.audio_file:
            st.subheader("🔊 Listen to Summary")
            audio_html = voice_service.get_audio_player_html(st.session_state.audio_file)
            st.markdown(audio_html, unsafe_allow_html=True)
            
            # Download button for audio
            with open(st.session_state.audio_file, 'rb') as f:
                st.download_button(
                    label="⬇️ Download Audio",
                    data=f,
                    file_name=f"summary_{language}.mp3",
                    mime="audio/mp3"
                )
        
        # Download summary as text
        st.download_button(
            label="⬇️ Download Summary (Text)",
            data=st.session_state.summary,
            file_name=f"legal_summary_{language}.txt",
            mime="text/plain"
        )
        
        # Clear button
        if st.button("🗑️ Clear Summary"):
            st.session_state.summary = ""
            st.session_state.audio_file = None
            st.session_state.voice_text = ""
            if st.session_state.audio_file and os.path.exists(st.session_state.audio_file):
                os.remove(st.session_state.audio_file)
            st.rerun()
    else:
        ui.show_info("Choose an input method and click 'Generate Summary'")


def main():
    """Main application logic"""
    # Load custom CSS
    ui.load_custom_css()
    
    # Render header
    ui.render_header()
    
    # Render sidebar and get settings
    language, voice_enabled, voice_input_enabled = ui.render_sidebar()
    
    # Check Ollama connection
    if not ai_service.check_connection():
        st.error("⚠️ Cannot connect to Ollama. Please ensure it's running: `ollama serve`")
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        def input_content():
            document_text = render_input_section(language, voice_input_enabled)
            
            # Generate button
            if st.button("🚀 Generate Summary", use_container_width=True):
                generate_summary(document_text, language, voice_enabled)
        
        ui.render_feature_box(input_content)
    
    with col2:
        def output_content():
            render_output_section(language, voice_enabled)
        
        ui.render_feature_box(output_content)
    
    # Render footer
    ui.render_footer()


if __name__ == "__main__":
    main()
