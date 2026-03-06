"""
Utility Functions Module
Contains helper functions for the medical AI copilot application.
"""

import logging
from typing import List, Dict, Any
import json


def setup_logging(log_level: str = "INFO") -> logging.Logger:
    """Set up logging configuration.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
    
    Returns:
        Configured logger instance.
    """
    logging.basicConfig(
        level=getattr(logging, log_level),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger(__name__)


def save_json(data: Any, file_path: str) -> None:
    """Save data to a JSON file.
    
    Args:
        data: Data to save.
        file_path: Path to the output file.
    """
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_json(file_path: str) -> Any:
    """Load data from a JSON file.
    
    Args:
        file_path: Path to the JSON file.
    
    Returns:
        Loaded data.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def validate_documents(documents: List[Dict]) -> bool:
    """Validate that documents have required fields.
    
    Args:
        documents: List of document dictionaries to validate.
    
    Returns:
        True if all documents are valid.
    """
    required_fields = ['content', 'metadata']
    
    for doc in documents:
        for field in required_fields:
            if field not in doc:
                logging.warning(f"Document missing required field: {field}")
                return False
    
    return True


def truncate_text(text: str, max_length: int = 500) -> str:
    """Truncate text to maximum length.
    
    Args:
        text: Text to truncate.
        max_length: Maximum length of the output.
    
    Returns:
        Truncated text.
    """
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


def merge_documents(documents: List[Dict]) -> Dict[str, Any]:
    """Merge multiple documents into a single data structure.
    
    Args:
        documents: List of documents to merge.
    
    Returns:
        Merged document representation.
    """
    merged = {
        'document_count': len(documents),
        'total_content_length': sum(len(doc.get('content', '')) for doc in documents),
        'sources': [doc.get('metadata', {}).get('source', 'unknown') for doc in documents]
    }
    return merged
