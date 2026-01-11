"""
---------------------------------------------------------
Project: Intelligent Web Autoscraper (JayQ.io Edition)
Author:  JayQ
Email:   JayQ.io@proton.me
Description: Professional asynchronous scraper with 
             resource optimization and stealth features.
---------------------------------------------------------
"""

import json
import pathlib
import sys
from multiprocessing import Pool
# Import core logic components
from core import get_conversion_tasks, convert_document

def main():
    # 1. Path Initialization
    # Resolving the absolute base directory for relative path reliability
    base_dir = pathlib.Path(__file__).parent.resolve()
    config_path = base_dir / 'config.json'
    failed_tasks_path = base_dir / "failed_tasks.txt"

    # 2. Configuration Management
    if not config_path.exists():
        print(f"Error: Config file not found at {config_path}")
        return

    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except Exception as e:
        print(f"Error: Failed to parse config.json. Details: {e}")
        return
    
    # Mapping JSON configuration to local variables
    input_dir = config["input_dir"]       
    output_dir = config["output_dir"]     
    from_ext = config["from_ext"]         # e.g., [".docx", ".doc", ".rtf"]
    
    # Engine and concurrency settings
    libre_path = config["libre_path"]     # Path to soffice.exe
    to_ext = config["to_ext"]             # Output format (e.g., "pdf")
    max_workers = config.get("max_workers", 4) 
    conversion_mode = config.get("conversion_mode", 0) # 0: Mirror, 1: Collect
    
    # 3. Pre-scanning Task Queue
    # Calculating total workload before starting the process pool
    tasks = get_conversion_tasks(input_dir, output_dir, conversion_mode, from_ext)
    total_tasks = len(tasks)
    
    if total_tasks == 0:
        print(f"No files found matching criteria: {from_ext}")
        return
        
    print(f"--- Conversion Profile ---")
    print(f"Mode: {'Mirror (Preserve Structure)' if conversion_mode == 0 else 'Collect (Flat Output)'}")
    print(f"Tasks: {total_tasks} files detected.")
    print(f"Parallelism: Using {max_workers} worker processes.")
    print(f"--------------------------")
    
    # 4. Logger Reset
    # Truncate existing log file for a fresh start
    with open(failed_tasks_path, 'w', encoding='utf-8') as f:
        f.write("") 

    # 5. Parallel Execution Core
    success_count = 0
    fail_count = 0

    # Utilizing multiprocessing.Pool for heavy I/O and CPU tasks
    with Pool(processes=max_workers) as pool:
        results = []
        for source_file, target_dir in tasks:
            # Dispatch tasks asynchronously to the pool
            r = pool.apply_async(
                convert_document, 
                (libre_path, source_file, target_dir, to_ext, str(failed_tasks_path))
            )
            results.append((r, source_file))

        # 6. Real-time Progress Tracking
        for r, source_file in results:
            try:
                # Wait for task signal
                is_success = r.get(timeout=None)
                if is_success:
                    success_count += 1
                    status = "OK"
                else:
                    fail_count += 1
                    status = "FAIL"
            except Exception as e:
                fail_count += 1
                status = f"ERROR: {str(e)}"
            
            # Formatted progress output
            print(f"[{success_count + fail_count}/{total_tasks}] {status}: {source_file.name}")

    # 7. Statistics Recap
    print("\n" + "="*40)
    print("WORKFLOW COMPLETED")
    print(f"Total: {total_tasks} | Success: {success_count} | Failed: {fail_count}")
    if fail_count > 0:
        print(f"Error report generated at: {failed_tasks_path}")
    print("="*40)

if __name__ == "__main__":
    main()