# ◈ SU Spotlight — Salymbekov University

> Профессиональный хаб студентов Anti-College (CS & IT направления)  
> Живые портфолио · AI-матчмейкинг · Аналитика · QR-визитки

---

## 🚀 Быстрый старт

### 1. Клонируй или скачай проект

```bash
git clone https://github.com/your-repo/su-spotlight.git
cd su_spotlight
```

### 2. Создай виртуальное окружение и активируй его

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Установи зависимости

```bash
pip install -r requirements.txt
```

### 4. Запусти сервер (БД создастся автоматически)

```bash
python app.py
```

Открой браузер: **http://localhost:5000**

---

## 🔐 Демо-аккаунты

| Email | Пароль | Группа |
|-------|--------|--------|
| ramazan@su.edu.kg | demo1234 | CS-13-25 |
| aizat@su.edu.kg | demo1234 | CS-13-25 |
| nurlan@su.edu.kg | demo1234 | IT-14-25 (AI) |
| diana@su.edu.kg | demo1234 | IT-14-25 (Web) |

---

## 📁 Структура проекта

```
su_spotlight/
├── app.py              # Точка входа, маршруты Flask
├── extensions.py       # SQLAlchemy, LoginManager (без circular imports)
├── models.py           # БД: User, Profile, Analytics, Achievement
├── forms.py            # Flask-WTF формы с валидацией
├── auth.py             # Blueprint: регистрация / вход / выход
├── helpers.py          # Portfolio Strength, матчмейкинг, QR-код
├── requirements.txt
├── README.md
├── static/
│   ├── css/style.css   # Glassmorphism + Neon дизайн-система
│   └── js/main.js      # Конвертер валют + AI-чат
└── templates/
    ├── base.html        # Навигация, виджеты, footer
    ├── index.html       # Главная: тикер, spotlight, сетка студентов
    ├── register.html    # Регистрация с выбором группы
    ├── login.html       # Вход
    ├── profile.html     # Публичный профиль + QR + партнёры
    ├── dashboard.html   # Личный кабинет с аналитикой
    ├── edit_profile.html# Редактирование профиля
    └── resume.html      # Печатное резюме (1 страница)
```

---

## ✨ Ключевые функции

| Функция | Описание |
|---------|----------|
| **Регистрация** | Только студенты разрешённых групп (CS-11-25 ... IT-14-25) |
| **Portfolio Strength** | % заполненности профиля — аналог YouTube-аналитики |
| **Smart Matchmaking** | Алгоритм поиска дополняющих специалистов по стеку |
| **QR-визитка** | Генерация QR-кода на профиль (библиотека `qrcode`) |
| **Конвертер валют** | KGS / USD / RUB — виджет в левом углу |
| **AI-ассистент** | Чат-пузырь с советами по карьере |
| **Резюме PDF** | Печатная версия профиля (Ctrl+P → Сохранить как PDF) |
| **Achievement Ticker** | Новостная лента достижений студентов |
| **Spotlight** | Студент недели — самый просматриваемый профиль |

---

## ⚙️ Переменные окружения (продакшн)

```bash
export SECRET_KEY="your-secret-key-here"
export DATABASE_URL="postgresql://user:pass@localhost/su_spotlight"
```

---

## 🤝 Разработано для Anti-College · Salymbekov University · Bishkek 🇰🇬
