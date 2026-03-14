import os
import sys
from pathlib import Path

def rename_files(folder_path, prefix):
    """Rename all files in folder with prefix and index."""
    folder = Path(folder_path)
    
    if not folder.exists() or not folder.is_dir():
        print(f"Error: '{folder_path}' is not a valid directory")
        return
    
    # Get all files (not directories)
    files = [f for f in folder.iterdir() if f.is_file()]
    
    if not files:
        print(f"No files found in '{folder_path}'")
        return
    
    # Sort files for consistent ordering
    files.sort()
    
    # Rename each file
    for index, file in enumerate(files, start=1):
        extension = file.suffix  # e.g., '.png', '.jpeg'
        new_name = f"{prefix}-{index}{extension}"
        new_path = folder / new_name
        
        file.rename(new_path)
        print(f"Renamed: {file.name} -> {new_name}")
    
    print(f"\nSuccessfully renamed {len(files)} files")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python rename_files.py <folder_path> <prefix>")
        sys.exit(1)
    
    folder_path = sys.argv[1]
    prefix = sys.argv[2]
    
    rename_files(folder_path, prefix)