const RATES = {
  KGS_TO_USD: 0.01147, KGS_TO_RUB: 1.043,
  USD_TO_KGS: 87.2,    USD_TO_RUB: 91.0,
  RUB_TO_KGS: 0.96,    RUB_TO_USD: 0.011,
};
 
function toggleCurrency() {
  const body   = document.getElementById('currencyBody');
  const toggle = document.getElementById('currencyToggle');
  const hidden = body.style.display === 'none';
  body.style.display = hidden ? 'flex' : 'none';
  toggle.textContent = hidden ? '▲' : '▼';
}
 
function convertCurrency() {
  const amount = parseFloat(document.getElementById('currencyAmount').value) || 0;
  const from   = document.getElementById('currencyFrom').value;
  const el     = document.getElementById('currencyResult');
 
  const results = [];
  const targets = ['KGS', 'USD', 'RUB'].filter(c => c !== from);
 
  targets.forEach(to => {
    const key  = `${from}_TO_${to}`;
    const rate = RATES[key];
    if (rate) {
      const converted = (amount * rate).toFixed(2);
      const symbols   = { KGS: 'с', USD: '$', RUB: '₽' };
      results.push(`${converted} ${symbols[to]}`);
    }
  });
 
  el.textContent = results.join('  |  ');
}
 
// Конвертируем при изменении значений
document.addEventListener('DOMContentLoaded', () => {
  const inp = document.getElementById('currencyAmount');
  const sel = document.getElementById('currencyFrom');
  if (inp) inp.addEventListener('input', convertCurrency);
  if (sel) sel.addEventListener('change', convertCurrency);
  convertCurrency(); // первичный расчёт
});
 
// ─── AI-Ассистент ───────────────────────────────────────
 
function toggleChat() {
  document.getElementById('aiChat').classList.toggle('open');
}
 
// Предзаготовленные ответы AI (без API-ключа)
const AI_REPLIES = [
  'Добавь GitHub-ссылку в профиль — это первое, на что смотрят работодатели! 🔗',
  'Напиши в Bio 2-3 предложения: кто ты, что умеешь, чем занимаешься. Это повышает Portfolio Strength!',
  'Ищешь партнёра по проекту? Заполни свой стек технологий — система сама найдёт дополняющих специалистов.',
  'Совет: добавь видео-демо своего проекта на YouTube. Профили с видео получают в 3x больше просмотров!',
  'Для студентов CS: изучи Docker и PostgreSQL — это самые востребованные навыки в 2025.',
  'Для IT (Web): React + Node.js — золотой стандарт. Добавь их в свой стек!',
  'Для IT (AI): PyTorch или TensorFlow? Оба хороши, но PyTorch лидирует в исследованиях.',
  'QR-код на твоём профиле — это твоя цифровая визитка. Распечатай и раздавай на ивентах! 📱',
  'SU Spotlight — лучшее место для нетворкинга внутри Anti-College. Приглашай однокурсников! 🚀',
];
 
let aiReplyIndex = 0;
 
function sendAI() {
  const input   = document.getElementById('aiInput');
  const messages= document.getElementById('aiMessages');
  const text    = input.value.trim();
  if (!text) return;
 
  // Сообщение пользователя
  const userMsg = document.createElement('div');
  userMsg.className = 'ai-msg ai-msg-user';
  userMsg.textContent = text;
  messages.appendChild(userMsg);
  input.value = '';
 
  // Имитация ответа с задержкой
  setTimeout(() => {
    const botMsg = document.createElement('div');
    botMsg.className = 'ai-msg ai-msg-bot';
    botMsg.textContent = AI_REPLIES[aiReplyIndex % AI_REPLIES.length];
    messages.appendChild(botMsg);
    messages.scrollTop = messages.scrollHeight;
    aiReplyIndex++;
  }, 600);
 
  messages.scrollTop = messages.scrollHeight;
}
 
