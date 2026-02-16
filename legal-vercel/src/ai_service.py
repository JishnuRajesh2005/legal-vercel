"""
AI Service Module
Handles communication with Ollama Llama3 model
"""

import requests
from typing import Optional
from config import OLLAMA_BASE_URL, OLLAMA_MODEL, REQUEST_TIMEOUT, PROMPTS


class AIService:
    """Service for interacting with Ollama AI model"""
    
    def __init__(self, base_url: str = OLLAMA_BASE_URL, model: str = OLLAMA_MODEL):
        """
        Initialize AI Service
        
        Args:
            base_url: Ollama API base URL
            model: Model name to use
        """
        self.base_url = base_url
        self.model = model
        self.api_url = f"{base_url}/api/generate"
    
    def check_connection(self) -> bool:
        """
        Check if Ollama service is running
        
        Returns:
            True if connected, False otherwise
        """
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def generate_summary(self, text: str, language: str = "English") -> str:
        """
        Generate summary using Ollama Llama3
        
        Args:
            text: Legal document text to summarize
            language: Target language for summary
            
        Returns:
            Generated summary or error message
        """
        # Get prompt template for language
        prompt_template = PROMPTS.get(language, PROMPTS["English"])
        prompt = prompt_template.format(text=text)
        
        try:
            # Call Ollama API
            response = requests.post(
                self.api_url,
                json={
                    'model': self.model,
                    'prompt': prompt,
                    'stream': False
                },
                timeout=REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                result = response.json()
                summary = result.get('response', 'No summary generated')
                return summary
            else:
                return f"Error: Unable to connect to Ollama (Status: {response.status_code})"
        
        except requests.exceptions.ConnectionError:
            return "Error: Cannot connect to Ollama. Please ensure Ollama is running (ollama serve)"
        
        except requests.exceptions.Timeout:
            return "Error: Request timed out. The document might be too long."
        
        except Exception as e:
            return f"Error: {str(e)}"
    
    def generate_streaming_summary(self, text: str, language: str = "English"):
        """
        Generate summary with streaming response
        
        Args:
            text: Legal document text to summarize
            language: Target language for summary
            
        Yields:
            Chunks of generated text
        """
        prompt_template = PROMPTS.get(language, PROMPTS["English"])
        prompt = prompt_template.format(text=text)
        
        try:
            response = requests.post(
                self.api_url,
                json={
                    'model': self.model,
                    'prompt': prompt,
                    'stream': True
                },
                stream=True,
                timeout=REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                for line in response.iter_lines():
                    if line:
                        import json
                        chunk = json.loads(line)
                        if 'response' in chunk:
                            yield chunk['response']
            else:
                yield f"Error: Status {response.status_code}"
        
        except Exception as e:
            yield f"Error: {str(e)}"
    
    @staticmethod
    def format_summary(summary: str) -> str:
        """
        Format summary for better readability
        
        Args:
            summary: Raw summary text
            
        Returns:
            Formatted summary
        """
        # Basic formatting
        summary = summary.strip()
        
        # Remove excessive newlines
        while '\n\n\n' in summary:
            summary = summary.replace('\n\n\n', '\n\n')
        
        return summary
