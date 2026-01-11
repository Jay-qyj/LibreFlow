"""
---------------------------------------------------------
Project: Intelligent Web Autoscraper (JayQ.io Edition)
Author:  JayQ
Email:   JayQ.io@proton.me
Description: Professional asynchronous scraper with 
             resource optimization and stealth features.
---------------------------------------------------------
"""

import pathlib
from datetime import datetime

def log_failure(log_file_path: pathlib.Path, source_path: pathlib.Path, error_reason: str):
    """
    Thread-safe failure logging (Windows-compatible append mode).
    """
    # Defensive directory creation
    log_file_path.parent.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] SOURCE: {source_path} | REASON: {error_reason}\n"
    
    # Atomic-style append for basic multi-process safety
    with open(log_file_path, "a", encoding="utf-8") as f:
        f.write(entry)