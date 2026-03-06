"""
Medical AI Copilot - Main Application Module
Main entry point for the medical AI Q&A system.
"""

from config import Config
from ingest import IngestManager
from retrieve import RetrievalEngine
from qa import QAEngine


def main():
    """Initialize and run the medical AI copilot application."""
    config = Config()
    
    # Initialize components
    ingest_manager = IngestManager(config)
    retrieval_engine = RetrievalEngine(config)
    qa_engine = QAEngine(config)
    
    print("Medical AI Copilot initialized successfully.")


if __name__ == "__main__":
    main()
