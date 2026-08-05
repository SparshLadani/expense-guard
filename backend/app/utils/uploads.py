import os
import uuid
from flask import current_app

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "pdf", "heic"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def save_receipt(file_storage):
    original_name = file_storage.filename
    if not original_name or not allowed_file(original_name):
        raise ValueError("unsupported file type")

    ext = original_name.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}_{original_name}"
    dest_path = os.path.join(current_app.config["UPLOAD_FOLDER"], unique_name)
    file_storage.save(dest_path)
    return unique_name
