# file__organizer.py

# tags: automation, file system, os, shutil, loops, conditions
import os
import shutil

# Directories name
IMAGE_DIR = "IMAGES/"
SVG_DIR = "SVG/"
DOCUMENT_DIR = "DOCUMENTS/"
VIDEOS_DIR = "VIDEOS/"
SCREENSHOT_DIR = "SCREENSHOT/"
MUSIC_DIR = "MUSIC/"
MEDIA_DIR = "MEDIA/"
OTHERS_DIR = "OTHERS/"

DIRECTORIES = [IMAGE_DIR, SVG_DIR, DOCUMENT_DIR, VIDEOS_DIR, SCREENSHOT_DIR, MUSIC_DIR, MEDIA_DIR, OTHERS_DIR]

# File extensions for categorization
IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif']
DOCUMENT_EXTENSIONS = ['.doc', '.docx', '.pdf', '.txt']
MUSIC_EXTENSIONS = ['.mp3', '.wav', '.aac','.mp4']
SCREENSHOT_EXTENSIONS = ['.png', '.jpg', '.jpeg']
VIDEOS_EXTENSIONS = ['.mp4', '.avi', '.mkv', '.mov']
SVG_EXTENSIONS = ['.svg']

def create_directories(base_folder, directory_name):
    # for directory in DIRECTORIES:
    #     dir_path = os.path.join(base_folder, directory)
    #     if not os.path.exists(dir_path):
    #         os.makedirs(dir_path)
    dir_path = os.path.join(base_folder, directory_name)
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
    return dir_path

def move_file(file_path, dest_folder, filename):
    shutil.move(file_path, os.path.join(dest_folder, filename))

# Define folder to organize
def organize_files(target_folder):
    for filename in os.listdir(target_folder):
        # Get the file path
        file_path = os.path.join(target_folder,filename)

        # Check if it is a file (not a directory)
        if os.path.isfile(file_path):
            # Get the file extension
            file_extension = os.path.splitext(filename)[1].lower()

            # Check the file extension and move to corresponding folder
            if file_extension in IMAGE_EXTENSIONS:
                if "screenshot" in os.path.basename(file_path).lower():
                    dest_folder = create_directories(os.path.join(target_folder), SCREENSHOT_DIR)
                else:
                    dest_folder = create_directories(os.path.join(target_folder), IMAGE_DIR)
                move_file(file_path, dest_folder, filename)

            elif file_extension in DOCUMENT_EXTENSIONS:
                dest_folder = create_directories(os.path.join(target_folder), DOCUMENT_DIR)
                move_file(file_path, dest_folder, filename)
            elif file_extension in MUSIC_EXTENSIONS:
                dest_folder = create_directories(os.path.join(target_folder), MUSIC_DIR)
                move_file(file_path, dest_folder, filename)
            elif file_extension in VIDEOS_EXTENSIONS:
                dest_folder = create_directories(os.path.join(target_folder), VIDEOS_DIR)
                move_file(file_path, dest_folder, filename)
            elif file_extension in SVG_EXTENSIONS:
                dest_folder = create_directories(os.path.join(target_folder), SVG_DIR)
                move_file(file_path, dest_folder, filename)

            else:
                dest_folder = create_directories(os.path.join(target_folder), OTHERS_DIR)
                move_file(file_path, dest_folder, filename)

def main():
    target_folder = input("Enter the path of the folder to organize: ")
    organize_files(target_folder)

if __name__ == "__main__":
    main()