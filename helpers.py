"""
helpers.py — Вспомогательные функции:
  - подсчёт силы портфолио
  - умный матчмейкинг партнёров
  - генерация QR-кода
  - запись просмотров профиля
"""

import io
import base64
from extensions import db
from models import User, Profile, Analytics

# ─── Матрица компетенций для матчмейкинга ────────────────────────────────────

COMPLEMENTARY = {
    'python':      ['ui/ux', 'figma', 'video editing', 'design'],
    'backend':     ['frontend', 'ui/ux', 'react', 'vue', 'design'],
    'django':      ['react', 'vue', 'figma', 'ui/ux'],
    'ml':          ['data visualization', 'frontend', 'ui/ux'],
    'ai':          ['frontend', 'ui/ux', 'video editing'],
    'data science':['frontend', 'visualization', 'design'],
    'java':        ['ui/ux', 'android', 'figma'],
    'frontend':    ['python', 'backend', 'django', 'node'],
    'react':       ['python', 'backend', 'node', 'django'],
    'vue':         ['python', 'backend', 'django'],
    'design':      ['python', 'backend', 'ml', 'java'],
    'ui/ux':       ['python', 'backend', 'flutter', 'java'],
    'figma':       ['backend', 'python', 'flutter'],
    'video editing':['python', 'backend', 'ai', 'ml'],
    'flutter':     ['backend', 'python', 'django'],
    'node':        ['react', 'vue', 'design', 'ui/ux'],
}


def get_portfolio_strength(profile: Profile) -> int:
    """
    Возвращает % силы портфолио (0–100) на основе заполненности полей.
    Каждое поле — часть от суммы весов.
    """
    weights = {
        'headline':      15,
        'bio':           20,
        'tech_stack':    20,
        'github_link':   15,
        'video_url':     15,
        'linkedin_link': 10,
        'telegram_link':  5,
    }
    if not profile:
        return 0

    score = 0
    tech = profile.get_tech_stack()

    if profile.headline:      score += weights['headline']
    if profile.bio:           score += weights['bio']
    if tech:                  score += weights['tech_stack']
    if profile.github_link:   score += weights['github_link']
    if profile.video_url:     score += weights['video_url']
    if profile.linkedin_link: score += weights['linkedin_link']
    if profile.telegram_link: score += weights['telegram_link']

    return min(score, 100)


def get_recommended_partners(user: User, limit: int = 4) -> list:
    """
    Находит рекомендованных партнёров на основе дополняющих навыков.
    Например: если я знаю Python → ищем UI/UX или Video Editing.
    """
    if not user.profile:
        return []

    my_stack = [t.lower().strip() for t in user.profile.get_tech_stack()]
    wanted_skills = set()

    for skill in my_stack:
        for key, complements in COMPLEMENTARY.items():
            if key in skill:
                wanted_skills.update(complements)

    if not wanted_skills:
        # Если нет совпадений — возвращаем случайных пользователей
        return User.query.filter(User.id != user.id).limit(limit).all()

    # Ищем пользователей, у которых есть хотя бы один нужный навык
    candidates = User.query.filter(User.id != user.id).all()
    matches = []
    for candidate in candidates:
        if not candidate.profile:
            continue
        c_stack = [t.lower().strip() for t in candidate.profile.get_tech_stack()]
        for skill in c_stack:
            if any(w in skill for w in wanted_skills):
                matches.append(candidate)
                break

    return matches[:limit]


def generate_qr_code(url: str) -> str:
    """
    Генерирует QR-код и возвращает base64 PNG для вставки в <img src="...">.
    Использует библиотеку qrcode.
    """
    try:
        import qrcode
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=8,
            border=2,
        )
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color='#00f5d4', back_color='#0f172a')
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        encoded = base64.b64encode(buffer.getvalue()).decode('utf-8')
        return f'data:image/png;base64,{encoded}'
    except ImportError:
        # Если qrcode не установлен — возвращаем пустую строку
        return ''


def record_profile_view(user_id: int, viewer_id) -> None:
    """
    Увеличивает счётчик просмотров профиля.
    Не считает просмотры самого себя.
    """
    if viewer_id == user_id:
        return
    analytics = Analytics.query.filter_by(user_id=user_id).first()
    if analytics:
        analytics.increment()
        db.session.commit()
