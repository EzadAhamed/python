import os
import shutil

def files(folder):

    for file in os.listdir(folder):

        file_path = os.path.join(folder, file)

        if os.path.isfile(file_path):

            extension = file.split(".")[-1]

            folder_name = os.path.join(folder, extension + "_files")

            if not os.path.exists(folder_name):
                os.makedirs(folder_name)

            shutil.move(file_path, os.path.join(folder_name, file))

    print("Files organized successfully")

path = input("Enter folder path: ")
files(path)