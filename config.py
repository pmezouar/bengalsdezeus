import os

from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.environ.get('SECRET_KEY')

basedir = os.path.abspath(os.path.dirname(__file__))

if os.environ.get("RENDER"):
    SQLALCHEMY_DATABASE_URI = "sqlite:////var/data/app.db"
else:
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(basedir, 'app.db')}"

SQLALCHEMY_TRACK_MODIFICATIONS = False