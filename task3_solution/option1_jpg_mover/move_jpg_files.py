"""
Option 1: Move all .jpg files from a folder to a new folder
Uses: os, shutil modules
"""

import os
import shutil
from pathlib import Path

def move_jpg_files(source_folder, destination_folder):
    """
    Move all .jpg files from source_folder to destination_folder
    Creates destination folder if it doesn't exist
    """
    try:
        # Create destination folder if it doesn't exist
        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)
            print(f"✓ Created destination folder: {destination_folder}")
        
        # Find and move all .jpg files
        jpg_count = 0
        for filename in os.listdir(source_folder):
            if filename.lower().endswith('.jpg') or filename.lower().endswith('.jpeg'):
                source_path = os.path.join(source_folder, filename)
                destination_path = os.path.join(destination_folder, filename)
                
                # Handle duplicate filenames
                if os.path.exists(destination_path):
                    name, ext = os.path.splitext(filename)
                    destination_path = os.path.join(destination_folder, f"{name}_copy{ext}")
                
                shutil.move(source_path, destination_path)
                print(f"✓ Moved: {filename}")
                jpg_count += 1
        
        print(f"\n✓ Total files moved: {jpg_count}")
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    # Configure these paths
    SOURCE_FOLDER = "images"  # Folder with jpg files
    DESTINATION_FOLDER = "images_organized"  # Where to move them
    
    # Run the function
    move_jpg_files(SOURCE_FOLDER, DESTINATION_FOLDER)
