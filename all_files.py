import os
import time

def find_files_last_7_days(directory):
    current_time = time.time()
    seven_days_ago = current_time - (7 * 24 * 60 * 60)  # 7 days in seconds

    recent_files = []

    # Walk through all directories and files in the specified path
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            # Get the modification time of the file
            file_time = os.path.getmtime(file_path)

            if file_time >= seven_days_ago:
                recent_files.append((file_path, file_time))

    return recent_files

# Set the directory to Local Disk C
directory = "C:\\"

# Find files modified in the last 7 days in C drive
recent_files = find_files_last_7_days(directory)

if recent_files:
    print(f"Files modified in the last 7 days:")
    for file, mod_time in recent_files:
        print(f"{file} - Last modified: {time.ctime(mod_time)}")
else:
    print("No files found in the last 7 days.")
