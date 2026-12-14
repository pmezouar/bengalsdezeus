
import os

from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.environ.get('SECRET_KEY')

basedir = os.path.abspath(os.path.dirname(__file__))

if os.environ.get("RENDER"):
    SQLALCHEMY_DATABASE_URI = "sqlite:////var/data/app.db"
    UPLOAD_FOLDER = "/var/data/uploads"
else:
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(basedir, 'app.db')}"
    UPLOAD_FOLDER = os.path.join(
        basedir,
        'bengalsdezeus',
        'static',
        'bengalsdezeus',
        'images'
    )

SQLALCHEMY_TRACK_MODIFICATIONS = False
