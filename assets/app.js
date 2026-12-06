const menuButton = document.querySelector('.menu-button');
const nav = document.querySelector('.primary-nav');

if (menuButton && nav) {
  menuButton.addEventListener('click', () => {
    const open = menuButton.getAttribute('aria-expanded') === 'true';
    menuButton.setAttribute('aria-expanded', String(!open));
    nav.classList.toggle('is-open', !open);
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && nav.classList.contains('is-open')) {
      nav.classList.remove('is-open');
      menuButton.setAttribute('aria-expanded', 'false');
      menuButton.focus();
    }
  });
}

const cookieBanner = document.querySelector('.cookie-banner');
try {
  const isCookieSettingsPage = location.pathname.replace(/\/+$/, '') === '/cookies';
  if (cookieBanner && !isCookieSettingsPage && !localStorage.getItem('signal-cookie-choice')) {
    cookieBanner.hidden = false;
  }
} catch (_) {}

document.querySelectorAll('[data-cookie]').forEach((button) => {
  button.addEventListener('click', () => {
    try { localStorage.setItem('signal-cookie-choice', button.dataset.cookie); } catch (_) {}
    if (cookieBanner) cookieBanner.hidden = true;
  });
});

const quiz = document.querySelector('#site-quiz');
if (quiz) {
  let step = 1;
  const choices = [];
  quiz.querySelectorAll('[data-answer]').forEach((button) => {
    button.addEventListener('click', () => {
      choices.push(button.dataset.answer);
      quiz.querySelector(`[data-step="${step}"]`).hidden = true;
      step += 1;
      const next = quiz.querySelector(`[data-step="${step}"]`);
      const progress = quiz.querySelector('#quiz-progress');
      const progressLabel = quiz.querySelector('#quiz-progress-label');
      if (next) {
        next.hidden = false;
        progress.style.width = `${step * 33.333}%`;
        progressLabel.textContent = `Вопрос ${step} из 3`;
      } else {
        const isLanding = choices[0] === 'landing' && choices[1] !== 'yes';
        quiz.querySelector('#quiz-result-title').textContent = isLanding ? 'Лендинг' : 'Многостраничный сайт';
        quiz.querySelector('#quiz-result-text').textContent = isLanding
          ? 'Одна понятная страница обычно будет достаточно.'
          : 'Отдельные страницы помогут рассказать о каждой услуге.';
        quiz.querySelector('#quiz-result').hidden = false;
        progress.style.width = '100%';
        progressLabel.textContent = 'Результат готов';
      }
    });
  });
}

document.querySelectorAll('.callback-form').forEach((form) => {
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const status = form.querySelector('.form-status');
    if (!form.checkValidity()) {
      form.reportValidity();
      if (status) {
        status.className = 'form-status error';
        status.textContent = 'Введите e-mail и отметьте обязательное согласие.';
      }
      return;
    }
    const formData = new FormData(form);
    if (formData.get('website_check')) return;
    const subject = encodeURIComponent('Новая заявка с сайта — SIGNAL Dept.');
    const body = encodeURIComponent([
      `E-mail: ${formData.get('email') || ''}`,
      `Сайт: ${formData.get('website') || 'не указан'}`,
      '',
      'Согласие на обработку персональных данных получено.',
    ].join('\n'));
    if (status) {
      status.className = 'form-status';
      status.textContent = 'Спасибо! Заявка подготовлена. Откроется почтовое приложение для отправки на i.korchagin@me.com.';
    }
    window.location.href = `mailto:i.korchagin@me.com?subject=${subject}&body=${body}`;
  });
});
