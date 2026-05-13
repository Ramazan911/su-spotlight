"""
models.py — Схема базы данных SU Spotlight.
Таблицы: User, Profile, Analytics, Achievement.
"""

from extensions import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json

# ─── Константы ──────────────────────────────────────────────────────────────

ALLOWED_GROUPS = [
    'CS-11-25',
    'CS-12-25',
    'CS-13-25',
    'IT-14-25 (Web)',
    'IT-14-25 (AI)',
]

# ─── User ────────────────────────────────────────────────────────────────────

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id           = db.Column(db.Integer, primary_key=True)
    username     = db.Column(db.String(64),  unique=True, nullable=False)
    email        = db.Column(db.String(120), unique=True, nullable=False)
    password_hash= db.Column(db.String(256), nullable=False)
    group_name   = db.Column(db.String(32),  nullable=False)
    profile_pic  = db.Column(db.String(256), default='default.png')
    created_at   = db.Column(db.DateTime,    default=datetime.utcnow)

    # Связи
    profile      = db.relationship('Profile',   backref='user', uselist=False, cascade='all, delete-orphan')
    analytics    = db.relationship('Analytics', backref='user', uselist=False, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username} | {self.group_name}>'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ─── Profile ─────────────────────────────────────────────────────────────────

class Profile(db.Model):
    __tablename__ = 'profiles'

    id           = db.Column(db.Integer, primary_key=True)
    user_id      = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    headline     = db.Column(db.String(128), default='')   # Краткое Bio
    bio          = db.Column(db.Text,        default='')   # Длинное Bio
    tech_stack   = db.Column(db.Text,        default='[]') # JSON-строка списка технологий
    video_url    = db.Column(db.String(256), default='')   # YouTube / TikTok
    github_link  = db.Column(db.String(256), default='')
    linkedin_link= db.Column(db.String(256), default='')
    telegram_link= db.Column(db.String(256), default='')

    def get_tech_stack(self):
        """Возвращает tech_stack как список Python."""
        try:
            return json.loads(self.tech_stack)
        except (json.JSONDecodeError, TypeError):
            return []

    def set_tech_stack(self, items):
        """Принимает список и сохраняет как JSON."""
        self.tech_stack = json.dumps(items)

    def __repr__(self):
        return f'<Profile user_id={self.user_id}>'


# ─── Analytics ───────────────────────────────────────────────────────────────

class Analytics(db.Model):
    __tablename__ = 'analytics'

    id           = db.Column(db.Integer, primary_key=True)
    user_id      = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    views        = db.Column(db.Integer, default=0)
    last_viewed  = db.Column(db.DateTime, default=datetime.utcnow)

    def increment(self):
        self.views += 1
        self.last_viewed = datetime.utcnow()


# ─── Achievement (новостная лента) ────────────────────────────────────────────

class Achievement(db.Model):
    __tablename__ = 'achievements'

    id           = db.Column(db.Integer, primary_key=True)
    title        = db.Column(db.String(256), nullable=False)
    emoji        = db.Column(db.String(8),   default='🏆')
    created_at   = db.Column(db.DateTime,    default=datetime.utcnow)

    def __repr__(self):
        return f'<Achievement {self.title}>'
