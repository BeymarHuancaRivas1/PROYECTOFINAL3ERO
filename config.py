import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


def _database_url():

    url = os.environ.get("DATABASE_URL")
    if not url:
        return "sqlite:///" + os.path.join(BASE_DIR, "database", "clinica.db")

    for prefijo in ("postgres://", "postgresql://"):
        if url.startswith(prefijo):
            url = "postgresql+psycopg://" + url[len(prefijo):]
    return url


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "cambia-esta-clave-en-produccion")
    SQLALCHEMY_DATABASE_URI = _database_url()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    CLINICA_NOMBRE = "Cristel"
    CLINICA_SUBTITULO = "Odontología"
    CLINICA_INSTITUCION = "Clínica Odontológica · UPEA"
