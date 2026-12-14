import os
import uuid

from flask import current_app
from werkzeug.utils import secure_filename


# Save cat image
def save_cat_image(file):

    allowed_extensions = {'jpg', 'jpeg', 'png', 'webp'}

    if not file or not file.filename:
        return None

    filename = secure_filename(file.filename)

    if '.' not in filename:
        return None

    extension = filename.rsplit('.', 1)[-1].lower()

    if extension not in allowed_extensions:
        return None

    filename = f"{uuid.uuid4().hex}.{extension}"

    upload_folder = current_app.config['UPLOAD_FOLDER']

    os.makedirs(upload_folder, exist_ok=True)

    file.save(os.path.join(upload_folder, filename))

    # URL publique de l'image
    return f"/uploads/{filename}"


# Delete cat image
def delete_cat_image(file_path):

    if not file_path:
        return

    filename = os.path.basename(file_path)

    upload_folder = current_app.config['UPLOAD_FOLDER']

    file = os.path.join(upload_folder, filename)

    if os.path.isfile(file):
        os.remove(file)
        print('Image supprimée')
    else:
        print('Image introuvable')