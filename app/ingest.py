"""
Document Ingestion Module
Handles document loading, processing, and preparation for retrieval.
"""

import os
from typing import List
from pathlib import Path


class IngestManager:
    """Manages document ingestion and processing."""
    
    def __init__(self, config):
        """Initialize the ingestion manager.
        
        Args:
            config: Configuration object containing application settings.
        """
        self.config = config
        self.data_dir = config.data_dir
    
    def load_documents(self, directory: str = None) -> List[dict]:
        """Load documents from the specified directory.
        
        Args:
            directory: Path to the directory containing documents.
                      If None, uses config.data_dir.
        
        Returns:
            List of loaded documents with metadata.
        """
        if directory is None:
            directory = self.data_dir
        
        documents = []
        if os.path.exists(directory):
            for file in os.listdir(directory):
                if file.endswith(('.pdf', '.txt', '.md')):
                    file_path = os.path.join(directory, file)
                    doc = self._read_file(file_path)
                    documents.append(doc)
        
        return documents
    
    def _read_file(self, file_path: str) -> dict:
        """Read a single file and return document object.
        
        Args:
            file_path: Path to the file to read.
        
        Returns:
            Document dictionary with content and metadata.
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return {
            'file_path': file_path,
            'filename': os.path.basename(file_path),
            'content': content,
            'metadata': {'source': file_path}
        }
    
    def chunk_documents(self, documents: List[dict]) -> List[dict]:
        """Split documents into chunks for processing.
        
        Args:
            documents: List of documents to chunk.
        
        Returns:
            List of document chunks.
        """
        chunks = []
        chunk_size = self.config.chunk_size
        chunk_overlap = self.config.chunk_overlap
        
        for doc in documents:
            content = doc['content']
            # Simple chunking strategy
            for i in range(0, len(content), chunk_size - chunk_overlap):
                chunk = content[i:i + chunk_size]
                chunks.append({
                    'text': chunk,
                    'metadata': {**doc['metadata'], 'chunk_id': len(chunks)}
                })
        
        return chunks
    
    def process_documents(self, directory: str = None) -> List[dict]:
        """Load and process documents in one step.
        
        Args:
            directory: Path to the directory containing documents.
        
        Returns:
            List of processed document chunks.
        """
        documents = self.load_documents(directory)
        chunks = self.chunk_documents(documents)
        return chunks
