"""
extensions.py — Singleton-инициализация расширений Flask.
Импортируется в app.py и models.py, чтобы избежать circular imports.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()
