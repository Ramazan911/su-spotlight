"""
app.py — Точка входа SU Spotlight.
Запуск: python app.py
"""

from flask import (Flask, render_template, redirect, url_for,
                   flash, request, make_response, jsonify)
from flask_login import login_required, current_user
from extensions import db, login_manager
from models import User, Profile, Analytics, Achievement
from auth import auth_bp
from forms import ProfileForm
from helpers import (get_portfolio_strength, get_recommended_partners,
                     generate_qr_code, record_profile_view)
import json


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'su-spotlight-change-me-in-production'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///su_spotlight.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Войдите в систему для доступа.'
    login_manager.login_message_category = 'warning'

    app.register_blueprint(auth_bp, url_prefix='/auth')

    @app.route('/')
    def index():
        top_students = (
            User.query
            .join(Analytics, User.id == Analytics.user_id)
            .join(Profile, User.id == Profile.user_id)
            .order_by(Analytics.views.desc())
            .limit(12).all()
        )
        spotlight = top_students[0] if top_students else None
        achievements = Achievement.query.order_by(
            Achievement.created_at.desc()
        ).limit(15).all()
        return render_template('index.html',
                               students=top_students,
                               spotlight=spotlight,
                               achievements=achievements)

    @app.route('/profile/<username>')
    def profile(username):
        user = User.query.filter_by(username=username).first_or_404()
        viewer_id = current_user.id if current_user.is_authenticated else None
        record_profile_view(user.id, viewer_id)
        profile_url = url_for('profile', username=username, _external=True)
        qr_data = generate_qr_code(profile_url)
        partners = get_recommended_partners(user)
        strength = get_portfolio_strength(user.profile) if user.profile else 0
        tech_stack = user.profile.get_tech_stack() if user.profile else []
        return render_template('profile.html',
                               user=user,
                               qr_data=qr_data,
                               partners=partners,
                               strength=strength,
                               tech_stack=tech_stack,
                               profile_url=profile_url)

    @app.route('/dashboard')
    @login_required
    def dashboard():
        analytics = Analytics.query.filter_by(user_id=current_user.id).first()
        views    = analytics.views if analytics else 0
        strength = get_portfolio_strength(current_user.profile)
        partners = get_recommended_partners(current_user)
        tech_stack = current_user.profile.get_tech_stack() if current_user.profile else []
        return render_template('dashboard.html',
                               views=views,
                               strength=strength,
                               partners=partners,
                               tech_stack=tech_stack)

    @app.route('/edit-profile', methods=['GET', 'POST'])
    @login_required
    def edit_profile():
        prof = current_user.profile
        form = ProfileForm(obj=prof)
        if form.validate_on_submit():
            if not prof:
                prof = Profile(user_id=current_user.id)
                db.session.add(prof)
            prof.headline      = form.headline.data.strip()
            prof.bio           = form.bio.data.strip()
            prof.video_url     = form.video_url.data.strip()
            prof.github_link   = form.github_link.data.strip()
            prof.linkedin_link = form.linkedin_link.data.strip()
            prof.telegram_link = form.telegram_link.data.strip()
            raw   = form.tech_stack.data.strip()
            items = [t.strip() for t in raw.split(',') if t.strip()] if raw else []
            prof.set_tech_stack(items)
            db.session.commit()
            flash('Профиль обновлён! 🎉', 'success')
            return redirect(url_for('dashboard'))
        if prof and request.method == 'GET':
            form.tech_stack.data = ', '.join(prof.get_tech_stack())
        return render_template('edit_profile.html', form=form)

    @app.route('/profile/<username>/resume')
    def export_resume(username):
        user = User.query.filter_by(username=username).first_or_404()
        tech_stack = user.profile.get_tech_stack() if user.profile else []
        return make_response(
            render_template('resume.html', user=user, tech_stack=tech_stack)
        )

    @app.route('/api/currency')
    def currency_api():
        rates = {
            'KGS_TO_USD': 0.01147, 'KGS_TO_RUB': 1.043,
            'USD_TO_KGS': 87.2,    'USD_TO_RUB': 91.0,
            'RUB_TO_KGS': 0.96,    'RUB_TO_USD': 0.011,
        }
        return jsonify(rates)

    return app


def seed_database(app):
    """Заполняет БД начальными данными."""
    with app.app_context():
        db.create_all()
        if Achievement.query.count() == 0:
            news = [
                Achievement(emoji='🏆', title='Ramazan Azamatov — 1-е место на Hackathon KG 2025!'),
                Achievement(emoji='🚀', title='CS-13-25 запустили стартап по автоматизации расписания'),
                Achievement(emoji='🎓', title='Студенты Anti-College прошли стажировку в Sberbank Technology'),
                Achievement(emoji='💡', title='AI-проект IT-14-25 попал в TopTech Kyrgyzstan'),
                Achievement(emoji='🌍', title='SU Spotlight запущен — добавьте свой профиль!'),
            ]
            db.session.add_all(news)

        sample_students = [
            dict(username='ramazan_azamatov', email='ramazan@su.edu.kg',
                 group='CS-13-25', password='demo1234',
                 headline='Python Backend Developer | Django & FastAPI',
                 bio='Студент CS-13-25. Разрабатываю backend на Django и FastAPI. Участник Hackathon KG 2025.',
                 stack=['Python', 'Django', 'FastAPI', 'PostgreSQL', 'Docker'],
                 github='https://github.com/ramazan-dev', views=342),
            dict(username='aizat_bekova', email='aizat@su.edu.kg',
                 group='CS-13-25', password='demo1234',
                 headline='Full-Stack Developer | React + Node.js',
                 bio='Создаю быстрые веб-приложения. React, Node, MongoDB.',
                 stack=['React', 'Node.js', 'MongoDB', 'TailwindCSS', 'Figma'],
                 github='https://github.com/aizat-dev', views=218),
            dict(username='nurlan_dzhaksybekov', email='nurlan@su.edu.kg',
                 group='IT-14-25 (AI)', password='demo1234',
                 headline='ML Engineer | PyTorch & Computer Vision',
                 bio='Исследую CV и NLP. Проекты по распознаванию лиц для умного кампуса.',
                 stack=['Python', 'PyTorch', 'OpenCV', 'Scikit-learn', 'Jupyter'],
                 github='https://github.com/nurlan-ml', views=189),
            dict(username='diana_osmonova', email='diana@su.edu.kg',
                 group='IT-14-25 (Web)', password='demo1234',
                 headline='UI/UX Designer & Frontend Developer',
                 bio='Дизайн-системы в Figma и реализация на Vue.js.',
                 stack=['Figma', 'Vue.js', 'CSS/SCSS', 'UI/UX', 'Framer'],
                 github='https://github.com/diana-design', views=156),
        ]

        for s in sample_students:
            if not User.query.filter_by(username=s['username']).first():
                user = User(username=s['username'], email=s['email'],
                            group_name=s['group'])
                user.set_password(s['password'])
                db.session.add(user)
                db.session.flush()
                prof = Profile(user_id=user.id, headline=s['headline'],
                               bio=s['bio'], github_link=s['github'])
                prof.set_tech_stack(s['stack'])
                analytics = Analytics(user_id=user.id, views=s['views'])
                db.session.add_all([prof, analytics])

        db.session.commit()
        print('✅ База данных инициализирована.')


app = create_app()

if __name__ == '__main__':
    seed_database(app)
    app.run(debug=True, port=5001)
