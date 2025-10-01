import os
import shutil

# Path where the folders should be created (same location as original folder)
base_path = "E:/mf/part1/aasssa"  # <-- CHANGE THIS to your path

# Path to the original folder containing the files and folders (original folder is 1tarnsportbase)
original_folder = os.path.join(base_path, "1tarnsportbase")

# Create 11 folders
for i in range(1, 12):
    folder_name = f"{i}tarnsportbase"  # Folder names will be 1tarnsportbase, 2tarnsportbase, etc.
    new_folder_path = os.path.join(base_path, folder_name)
    os.makedirs(new_folder_path, exist_ok=True)

    # Walk through the original folder (files and subdirectories)
    for root, dirs, files in os.walk(original_folder):
        # For each directory in the original folder, create the corresponding directory in the new folder
        for dir_name in dirs:
            # Create the directory structure inside the new folder
            original_dir_path = os.path.join(root, dir_name)
            new_dir_path = os.path.join(new_folder_path, os.path.relpath(original_dir_path, original_folder))
            os.makedirs(new_dir_path, exist_ok=True)
        
        # Copy all files into the new folder
        for file_name in files:
            original_file_path = os.path.join(root, file_name)
            new_file_path = os.path.join(new_folder_path, os.path.relpath(original_file_path, original_folder))
            
            # Check if the source and destination are the same file (to avoid self-copy)
            if original_file_path != new_file_path:
                shutil.copy(original_file_path, new_file_path)
            else:
                print(f"Skipping same file: {file_name}")

print("✅ All folders and files (including directories) copied successfully!")
