"""
forms.py — Формы с валидацией (Flask-WTF).
"""

from flask_wtf import FlaskForm
from wtforms import (StringField, PasswordField, SelectField,
                     TextAreaField, SubmitField, URLField)
from wtforms.validators import (DataRequired, Email, Length,
                                EqualTo, Optional, URL, ValidationError)
from models import User, ALLOWED_GROUPS


# ─── Регистрация ──────────────────────────────────────────────────────────────

class RegistrationForm(FlaskForm):
    username   = StringField('Имя пользователя',
                             validators=[DataRequired(), Length(3, 64)])
    email      = StringField('Email',
                             validators=[DataRequired(), Email()])
    group_name = SelectField('Группа',
                             choices=[(g, g) for g in ALLOWED_GROUPS],
                             validators=[DataRequired()])
    password   = PasswordField('Пароль',
                               validators=[DataRequired(), Length(6, 128)])
    confirm    = PasswordField('Подтвердите пароль',
                               validators=[DataRequired(), EqualTo('password')])
    submit     = SubmitField('Зарегистрироваться')

    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('Это имя уже занято.')

    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('Email уже зарегистрирован.')


# ─── Вход ────────────────────────────────────────────────────────────────────

class LoginForm(FlaskForm):
    email    = StringField('Email',   validators=[DataRequired(), Email()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    submit   = SubmitField('Войти')


# ─── Редактирование профиля ───────────────────────────────────────────────────

class ProfileForm(FlaskForm):
    headline      = StringField('Заголовок профиля',
                                validators=[Optional(), Length(max=128)])
    bio           = TextAreaField('О себе',
                                  validators=[Optional(), Length(max=1000)])
    tech_stack    = StringField('Стек технологий (через запятую)',
                                validators=[Optional(), Length(max=256)])
    video_url     = StringField('Ссылка на видео (YouTube/TikTok)',
                                validators=[Optional(), Length(max=256)])
    github_link   = StringField('GitHub',
                                validators=[Optional(), Length(max=256)])
    linkedin_link = StringField('LinkedIn',
                                validators=[Optional(), Length(max=256)])
    telegram_link = StringField('Telegram (@username)',
                                validators=[Optional(), Length(max=64)])
    submit        = SubmitField('Сохранить профиль')
