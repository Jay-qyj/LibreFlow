"""
---------------------------------------------------------
Project: Intelligent Web Autoscraper (JayQ.io Edition)
Author:  JayQ
Email:   JayQ.io@proton.me
Description: Professional asynchronous scraper with 
             resource optimization and stealth features.
---------------------------------------------------------
"""

import subprocess
import pathlib
import os
import hashlib
from .report_generator import log_failure

def convert_document(libre_path, source_file, target_dir, to_ext, log_path_str):
    """
    Handles the individual document conversion using LibreOffice Headless mode.
    Includes process isolation to prevent instance collisions.
    """
    # 1. Object Initialization
    libre_path = pathlib.Path(libre_path)
    source_file = pathlib.Path(source_file)
    target_dir = pathlib.Path(target_dir)
    log_path = pathlib.Path(log_path_str)
    ext_format = to_ext.lstrip('.')

    # 2. Advanced Process Isolation Logic
    # Creating a unique MD5 hash for each source to isolate UserInstallation profiles.
    # This is critical for thread-safety in LibreOffice multi-processing.
    unique_id = hashlib.md5(str(source_file).encode()).hexdigest()
    
    # LibreOffice expects environment paths in specific URI format (file:///...)
    profile_path = pathlib.Path(os.environ.get('TEMP', './temp')) / 'LO_Profiles' / unique_id
    user_profile_uri = f"file:///{profile_path.as_posix()}"

    cmd = [
        str(libre_path),
        f"-env:UserInstallation={user_profile_uri}",
        "--headless",
        "--convert-to", ext_format,
        "--outdir", str(target_dir),
        str(source_file)
    ]
    
    # 3. Task Execution
    try:
        if not target_dir.exists():
            target_dir.mkdir(parents=True, exist_ok=True)

        # Execute with a 120s timeout to prevent hanging processes
        result = subprocess.run(
            cmd, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            text=True,
            timeout=120
        )
        
        # 4. Success/Failure Handling
        if result.returncode == 0:
            return True
        else:
            # Capture CLI error stream for diagnostic logging
            err_log = f"Return Code {result.returncode}: {result.stderr.strip()}"
            log_failure(log_path, source_file, err_log)
            return False
            
    except Exception as e:
        # Catch Python-level exceptions (Timeout, Path errors, etc.)
        log_failure(log_path, source_file, f"Execution Error: {str(e)}")
        return False