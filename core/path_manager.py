"""
---------------------------------------------------------
Project: Intelligent Web Autoscraper (JayQ.io Edition)
Author:  JayQ
Email:   JayQ.io@proton.me
Description: Professional asynchronous scraper with 
             resource optimization and stealth features.
---------------------------------------------------------
"""

import os
import pathlib
from typing import List, Tuple, Union

def get_conversion_tasks(
    source_dir: str, 
    output_dir: str, 
    mode: int, 
    from_exts: Union[List[str], str]
) -> List[Tuple[pathlib.Path, pathlib.Path]]:
    """
    Scans source directory recursively and prepares task mapping.
    Mode 0: Mirror mode (Preserves directory tree).
    Mode 1: Collect mode (Aggregates all results into 'To_PDF').
    """
    if isinstance(from_exts, str):
        from_exts = [from_exts]
    
    # Normalize extensions for comparison
    valid_exts = [e.lower() if e.startswith('.') else f".{e.lower()}" for e in from_exts]
    tasks = []
    output_path = pathlib.Path(output_dir).resolve()
    
    # Folder setup for Collect Mode (Mode 1)
    collect_folder = "To_PDF"
    if mode != 0:
        (output_path / collect_folder).mkdir(parents=True, exist_ok=True)

    # Pre-building directory tree for Mirror Mode (Mode 0)
    if mode == 0:
        for root, _, _ in os.walk(source_dir):
            rel = pathlib.Path(root).relative_to(source_dir)
            (output_path / rel).mkdir(parents=True, exist_ok=True)
    
    # Deep file scanning
    for root, _, files in os.walk(source_dir):
        for f_name in files:
            # Ignore Office temporary/lock files
            if f_name.startswith('~$'): continue
            
            if pathlib.Path(f_name).suffix.lower() not in valid_exts: continue
            
            src_file = (pathlib.Path(root) / f_name).resolve()
            
            if mode == 0:
                # Calculate relative destination path
                rel_p = src_file.relative_to(source_dir).parent
                target_d = output_path / rel_p
            else:
                target_d = output_path / collect_folder
                
            tasks.append((src_file, target_d.resolve()))
    
    return tasks