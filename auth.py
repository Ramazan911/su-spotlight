"""
auth.py — Blueprint для регистрации, входа и выхода.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from models import User, Profile, Analytics
from forms import RegistrationForm, LoginForm

auth_bp = Blueprint('auth', __name__)


# ─── Регистрация ──────────────────────────────────────────────────────────────

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data.strip(),
            email=form.email.data.lower().strip(),
            group_name=form.group_name.data,
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.flush()  # получаем user.id до commit

        # Создаём пустой профиль и счётчик аналитики
        profile   = Profile(user_id=user.id)
        analytics = Analytics(user_id=user.id, views=0)
        db.session.add_all([profile, analytics])
        db.session.commit()

        flash('Аккаунт создан! Войдите в систему.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html', form=form)


# ─── Вход ────────────────────────────────────────────────────────────────────

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower().strip()).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            flash(f'Добро пожаловать, {user.username}! 🚀', 'success')
            return redirect(next_page or url_for('dashboard'))
        flash('Неверный email или пароль.', 'danger')

    return render_template('login.html', form=form)


# ─── Выход ───────────────────────────────────────────────────────────────────

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Вы вышли из системы.', 'info')
    return redirect(url_for('index'))
