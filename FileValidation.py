#FileValidation.py
import os

def validate_path(path):
    return os.path.exists(path)

def validate_file(path):
    return os.path.isfile(path)

def validate_folder(path):
    return os.path.isdir(path)