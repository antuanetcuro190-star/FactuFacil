import os

class Config:
    """Basic Flask configuration class."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///factufacil.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MONTHLY_RECEIPT_LIMIT = int(os.environ.get('MONTHLY_RECEIPT_LIMIT', 30))
