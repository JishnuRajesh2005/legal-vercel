"""
Document Processing Module
Handles extraction of text from various document formats
"""

import PyPDF2
import docx
from typing import Optional
import streamlit as st


class DocumentProcessor:
    """Handler for extracting text from different document types"""
    
    @staticmethod
    def extract_from_pdf(file) -> Optional[str]:
        """
        Extract text from PDF file
        
        Args:
            file: Uploaded file object
            
        Returns:
            Extracted text or None if error
        """
        try:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            st.error(f"Error reading PDF: {str(e)}")
            return None
    
    @staticmethod
    def extract_from_docx(file) -> Optional[str]:
        """
        Extract text from DOCX file
        
        Args:
            file: Uploaded file object
            
        Returns:
            Extracted text or None if error
        """
        try:
            doc = docx.Document(file)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            st.error(f"Error reading DOCX: {str(e)}")
            return None
    
    @staticmethod
    def extract_from_txt(file) -> Optional[str]:
        """
        Extract text from TXT file
        
        Args:
            file: Uploaded file object
            
        Returns:
            Extracted text or None if error
        """
        try:
            return file.read().decode('utf-8').strip()
        except Exception as e:
            st.error(f"Error reading TXT: {str(e)}")
            return None
    
    @classmethod
    def process_file(cls, file) -> Optional[str]:
        """
        Process uploaded file based on its type
        
        Args:
            file: Uploaded file object with name attribute
            
        Returns:
            Extracted text or None if error
        """
        if not file:
            return None
        
        file_type = file.name.split('.')[-1].lower()
        
        processors = {
            'pdf': cls.extract_from_pdf,
            'docx': cls.extract_from_docx,
            'txt': cls.extract_from_txt
        }
        
        processor = processors.get(file_type)
        if processor:
            return processor(file)
        else:
            st.error(f"Unsupported file type: {file_type}")
            return None
    
    @staticmethod
    def validate_text(text: str, min_length: int = 50) -> bool:
        """
        Validate if extracted text meets minimum requirements
        
        Args:
            text: Text to validate
            min_length: Minimum required length
            
        Returns:
            True if valid, False otherwise
        """
        if not text:
            return False
        return len(text.strip()) >= min_length
