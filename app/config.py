"""
Configuration Management Module
Handles all configuration settings for the medical AI copilot.
"""

import os
from dotenv import load_dotenv


class Config:
    """Configuration class for the application."""
    
    def __init__(self):
        """Initialize configuration from environment variables."""
        load_dotenv()
        
        # API Configuration
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.openai_model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
        
        # Database Configuration
        self.db_host = os.getenv("DB_HOST", "localhost")
        self.db_port = int(os.getenv("DB_PORT", "5432"))
        self.db_name = os.getenv("DB_NAME", "medical_ai")
        self.db_user = os.getenv("DB_USER")
        self.db_password = os.getenv("DB_PASSWORD")
        
        # Vector Store Configuration
        self.vector_store_type = os.getenv("VECTOR_STORE_TYPE", "faiss")
        self.embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
        
        # Application Configuration
        self.data_dir = os.getenv("DATA_DIR", "./data")
        self.chunk_size = int(os.getenv("CHUNK_SIZE", "1000"))
        self.chunk_overlap = int(os.getenv("CHUNK_OVERLAP", "200"))
        self.top_k = int(os.getenv("TOP_K", "5"))
        
    def validate(self):
        """Validate critical configuration parameters."""
        if not self.openai_api_key:
            raise ValueError("OPENAI_API_KEY not set in environment variables")
        return True
