import os

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

import enum
import logging as lg


# Datadb.Model Initialization
db = SQLAlchemy()


# User
class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True, index=True)
    username = db.Column(db.String(200), unique=True, nullable=False, index=True)
    password = db.Column(db.String(264), nullable=False)

    def __str__(self):
        return self.username


# Gender
class Gender(enum.Enum):
    male = 0
    female = 1


# Cat
class Cat(db.Model):
    __tablename__ = 'cats'

    id = db.Column(db.Integer, primary_key=True, index=True)
    img_path = db.Column(db.String(264), nullable=False)
    name = db.Column(db.String(264), nullable=False)
    birth_date = db.Column(db.String(10), nullable=False)
    gender = db.Column(db.Enum(Gender), nullable=False)
    dress = db.Column(db.String(64), nullable=False)
    eyes = db.Column(db.String(10), nullable=False)
    loof_number = db.Column(db.String(12), nullable=True)
    father = db.Column(db.String(264), nullable=True)
    mother = db.Column(db.String(264), nullable=True)
    is_kitten = db.Column(db.Boolean, nullable=False, default=True)

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    def __str__(self):
        return self.name


def init_db():
    db.drop_all()
    db.create_all()

    username = os.environ.get('USER_NAME')
    password_hash = os.environ.get('PASSWORD_HASH')

    user = User.query.filter_by(
        username=username
    ).first()

    if not user:
        db.session.add(
            User(
                username=username,
                password=password_hash
            )
        )
        db.session.commit()

    lg.warning("Database initialized!")