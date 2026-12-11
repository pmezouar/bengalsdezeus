import os
import uuid

from flask import current_app
from werkzeug.utils import secure_filename


# Save cat image
def save_cat_image(file):

    # Extensions autorisées
    allowed_extensions = {'jpg', 'jpeg', 'png', 'webp'}

    if not file or not file.filename:
        return None

    # Sécuriser le nom du fichier
    filename = secure_filename(file.filename)

    # Vérifier l'extension
    extension = filename.rsplit('.', 1)[-1].lower()

    if extension not in allowed_extensions:
        return None

    # Générer un nom unique
    filename = f"{uuid.uuid4().hex}.{extension}"

    # Définir le dossier de destination
    upload_folder = os.path.join(
        current_app.static_folder,
        'bengalsdezeus',
        'images'
        )

    # Créer le dossier s'il n'existe pas
    os.makedirs(upload_folder, exist_ok=True)

    # Enregistrer l'image
    file.save(os.path.join(upload_folder, filename))

    # Retourner le chemin relatif
    return f"/static/bengalsdezeus/images/{filename}"



# Delete cat image
def delete_cat_image(file_path):

    filename = file_path.replace('/static/bengalsdezeus/images/', '')
    
    upload_folder = os.path.join(
        current_app.static_folder,
        'bengalsdezeus',
        'images'
        )
    
    file = os.path.join(upload_folder, filename)

    if os.path.exists(file):
        os.remove(file)
        print('Image supprimée')
    else:
        print('Image introuvable')