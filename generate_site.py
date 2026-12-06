from pathlib import Path
from html import escape
import json

ROOT = Path(".")
EMAIL = "i.korchagin@me.com"
COMPANY = "SIGNAL Dept."
PHONE = "[Телефон +49 …]"

def faq_schema(items):
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in items
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def head(title, description, canonical="/", faq=None):
    schema = ""
    if faq:
        schema = faq_schema(faq)
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="canonical" href="https://signal-dept-production.up.railway.app{canonical}">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/styles.css">
  {schema}
</head>"""


def header(active=""):
    nav = [
        ("Услуги", "/#formats"),
        ("Как работаем", "/#process"),
        ("Примеры", "/#cases"),
        ("FAQ", "/#faq"),
        ("Контакты", "/#contact"),
    ]
    links = "".join(
        f'<a href="{href}" class="nav-link">{"Услуги" if i == 0 else label}</a>'
        for i, (label, href) in enumerate(nav)
    )
    return f"""
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="/" aria-label="{COMPANY} — главная"><img src="/assets/logo.svg" alt="{COMPANY}" width="368" height="80"></a>
    <button class="menu-button" type="button" aria-expanded="false" aria-controls="primary-nav"><span>Меню</span><span class="menu-mark" aria-hidden="true"></span></button>
    <nav id="primary-nav" class="primary-nav" aria-label="Основная навигация">
      <div class="nav-links">{links}</div>
      <a class="header-cta" href="#contact">Обсудить проект</a>
    </nav>
  </div>
</header>"""


def callback_form(form_id="callback-form"):
    return f"""
<form class="callback-form" id="{form_id}" novalidate>
  <div class="form-grid">
    <label><span>E-mail *</span><input type="email" name="email" autocomplete="email" required placeholder="name@example.com"></label>
    <label><span>Сайт</span><input type="url" name="website" autocomplete="url" placeholder="https://"></label>
  </div>
  <div class="consent">
    <input id="{form_id}-consent" type="checkbox" name="consent" required>
    <label for="{form_id}-consent">Согласен на обработку e-mail-адреса для ответа на заявку. Правовое основание — Art. 6 Abs. 1 lit. a DSGVO. Подробнее: <a href="/datenschutzerklarung/">Datenschutzerklärung</a></label>
  </div>
  <input class="honeypot" name="website_check" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="form-status" role="status" aria-live="polite"></div>
  <button type="submit" class="button button-primary">Отправить заявку <span aria-hidden="true">→</span></button>
</form>"""


def footer():
    return f"""
<footer class="site-footer">
  <div class="footer-grid">
    <div><strong>{COMPANY}</strong><p>Сайты · Системы · Приложения · ИИ-автоматизация</p></div>
    <div><strong>Услуги</strong><a href="/#formats">Создание сайтов</a><a href="/#formats">Лендинг</a><a href="/#formats">Многостраничные сайты</a></div>
    <div><strong>Материалы</strong><a href="/cases/">Кейсы</a><a href="/blog/">Блог</a></div>
    <div><strong>Контакты</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
  <div class="footer-legal">
    <span>© 2026 {COMPANY}</span>
    <nav aria-label="Правовые страницы"><a href="/impressum/">Impressum</a><a href="/datenschutzerklarung/">Datenschutzerklärung</a><a href="/cookies/">Cookie-Einstellungen</a></nav>
  </div>
</footer>
<div class="cookie-banner" id="cookie-settings" role="dialog" aria-label="Настройки cookie" hidden>
  <div><strong>Мы используем cookie</strong><p>Необходимые cookie работают без согласия. Аналитика и маркетинг включаются только с выбором пользователя.</p></div>
  <div class="cookie-actions"><button type="button" data-cookie="reject">Отклонить всё</button><a class="cookie-settings-link" href="/cookies/">Настроить</a><button type="button" class="button button-primary" data-cookie="accept">Принять всё</button></div>
</div>
<script src="/assets/app.js" defer></script>"""


def shell(title, description, canonical, body, faq=None):
    return head(title, description, canonical, faq) + f"<body>{header()}{body}{footer()}</body></html>"


def home():
    faq = [
        ("Что входит в стоимость лендинга?", "В лендинг входят помощь со структурой и текстами, дизайн, адаптация для телефона и компьютера и передача файлов готовой страницы. Домен и хостинг оплачиваются отдельно."),
        ("Сколько занимает создание сайта?", "Лендинг — 3 дня, многостраничный сайт — 5 дней. Срок считается со дня согласования технического задания."),
        ("Как проходит оплата?", "Оплата — после готовности сайта. Сумму и состав работ согласовываем до старта."),
        ("Как понять, что мне нужно: лендинг или многостраничный сайт?", "Если у вас одна услуга или одно предложение, обычно хватает лендинга. Если услуг несколько, лучше многостраничный сайт."),
        ("У меня нет готовых текстов. Это проблема?", "Нет. Мы задаём вопросы и собираем текст из ваших ответов."),
        ("Можно ли сделать заявки в одном месте?", "Да. Кабинет для заявок и записей возможен как отдельная работа."),
        ("Можно ли начать с лендинга, а потом расширить сайт?", "Да. Сайт можно сделать с расчётом на дальнейшее развитие."),
        ("Делаете ли вы интернет-магазины?", "Да. Состав, срок и стоимость определяются после обсуждения товаров и способа принятия заказов."),
        ("Мои данные в безопасности?", "Персональные данные обрабатываются по правилам GDPR только для ответа на заявку."),
    ]
    faq_html = "".join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in faq)
    body = f"""
<main id="main">
  <section class="hero">
    <div class="hero-grid">
      <div class="hero-copy">
        <span class="eyebrow">Цифровые решения для бизнеса</span>
        <h1>Создание сайтов для бизнеса и специалистов</h1>
        <p class="hero-lead">Сделаем лендинг или многостраничный сайт, на котором вашим клиентам сразу понятно, что вы предлагаете и как с вами связаться. Разбираться в технике не нужно — объясним каждый шаг простыми словами.</p>
        <div class="hero-actions"><a class="button button-primary" href="#contact">Обсудить проект <span>→</span></a><a class="button button-secondary" href="mailto:{EMAIL}">Написать на e-mail</a></div>
        <div class="quick-facts"><span>Лендинг — 3 дня</span><span>Многостраничный — 5 дней</span><span>Оплата после готовности</span></div>
      </div>
      <div class="hero-visual" aria-label="Процесс создания сайта">
        <div class="browser-frame"><div class="browser-bar"><span></span><span></span><span></span></div><div class="generator"><span>Промпт</span><strong>Нужен понятный сайт для моей услуги</strong><div class="generator-line"></div><div class="generator-result"><span>Структура</span><span>Дизайн</span><span>Запуск</span></div></div></div>
      </div>
    </div>
  </section>

  <section class="section" id="formats">
    <div class="section-heading"><span class="eyebrow">Два формата</span><h2>Лендинг или многостраничный сайт</h2><p>Итоговую сумму и дату готовности назовём до старта работ.</p></div>
    <div class="format-grid">
      <article class="format-card">
        <div class="format-top"><span>Лендинг</span><strong>3 дня</strong></div>
        <p>Одна страница: что вы предлагаете, как проходит работа, почему вам можно доверять и как с вами связаться.</p>
        <h3>Подходит для</h3><p>Одной услуги, одного предложения или рекламной кампании.</p>
        <h3>Что входит</h3><ul><li>Структура и тексты</li><li>Дизайн страницы</li><li>Адаптация для телефона и компьютера</li><li>Передача готовых файлов</li></ul>
        <a class="text-link" href="#contact">Обсудить лендинг →</a>
      </article>
      <article class="format-card format-card-accent">
        <div class="format-top"><span>Многостраничный сайт</span><strong>5 дней</strong></div>
        <p>Несколько удобных страниц: главная, услуги, о вас и контакты — состав определим вместе до старта.</p>
        <h3>Подходит для</h3><p>Нескольких услуг, направлений и частного специалиста.</p>
        <h3>Что входит</h3><ul><li>Структура страниц и тексты</li><li>Дизайн всех страниц</li><li>Адаптация для телефона и компьютера</li><li>Передача готового сайта</li></ul>
        <a class="text-link" href="#contact">Обсудить сайт →</a>
      </article>
    </div>
  </section>

  <section class="section selector-section" id="selector">
    <div class="section-heading"><span class="eyebrow">Подбор формата за три шага</span><h2>Не знаете, что выбрать? Подскажем</h2></div>
    <div class="quiz" id="site-quiz">
      <div class="quiz-progress"><span id="quiz-progress-label">Вопрос 1 из 3</span><div><i id="quiz-progress"></i></div></div>
      <div class="quiz-step" data-step="1"><h3>У вас одна услуга или несколько направлений?</h3><button type="button" data-answer="landing">Одна услуга</button><button type="button" data-answer="multi">Несколько услуг</button></div>
      <div class="quiz-step" data-step="2" hidden><h3>Нужен ли отдельный раздел о каждой услуге?</h3><button type="button" data-answer="no">Нет</button><button type="button" data-answer="yes">Да</button></div>
      <div class="quiz-step" data-step="3" hidden><h3>Планируете развивать сайт дальше?</h3><button type="button" data-answer="no">Нет пока</button><button type="button" data-answer="yes">Да</button></div>
      <div class="quiz-result" id="quiz-result" hidden><span class="eyebrow">Подходящий формат</span><h3 id="quiz-result-title">Лендинг</h3><p id="quiz-result-text">Одна понятная страница обычно будет достаточно.</p><a class="button button-primary" href="#contact">Оставить e-mail <span>→</span></a></div>
    </div>
  </section>

  <section class="section" id="process">
    <div class="section-heading"><span class="eyebrow">Как проходит работа</span><h2>На каждом шаге понятно, что происходит</h2></div>
    <div class="process-grid">
      <article class="process-card"><img src="/assets/process/process-series-01-flow.png" alt="Схема последовательности работы над проектом" loading="lazy"><span>01</span><h3>Слушаем и подсказываем</h3><p>Созваниваемся или переписываемся, задаём вопросы и подбираем формат.</p></article>
      <article class="process-card"><img src="/assets/process/process-series-02-modular-assembly.png" alt="Схема модульной сборки сайта" loading="lazy"><span>02</span><h3>Договариваемся заранее</h3><p>Составляем ТЗ вместе, фиксируем стоимость и дату готовности до начала срока.</p></article>
      <article class="process-card"><img src="/assets/process/process-series-03-feedback-loop.png" alt="Схема обратной связи и согласования" loading="lazy"><span>03</span><h3>Согласуем крупные блоки</h3><p>Показываем работу по мере готовности и предлагаем решение, которое помогает заявкам.</p></article>
      <article class="process-card"><img src="/assets/process/process-series-04-branching-path.png" alt="Схема вариантов развития проекта" loading="lazy"><span>04</span><h3>Выбираем дальнейший путь</h3><p>При необходимости разделяем работу на этапы и согласовываем независимые направления развития.</p></article>
      <article class="process-card"><img src="/assets/process/process-series-05-calibration.png" alt="Схема проверки размеров и параметров" loading="lazy"><span>05</span><h3>Проверяем детали</h3><p>Проверяем дизайн, адаптивность, тексты и основные сценарии взаимодействия.</p></article>
      <article class="process-card"><img src="/assets/process/process-series-06-layered-system.png" alt="Схема связанной системы сайта" loading="lazy"><span>06</span><h3>Передаём и остаёмся на связи</h3><p>Передаём готовый проект, поясняем управление сайтом и остаёмся доступными после запуска.</p></article>
    </div>
  </section>

  <section class="section" id="cases">
    <div class="section-heading"><span class="eyebrow">Примеры работ</span><h2>Сайты, которые уже работают</h2><p>Можно открыть и посмотреть вживую.</p></div>
    <div class="cases-grid">
      <article><div class="case-preview case-one"><span>Private specialist</span></div><h3>Сайт частного специалиста</h3><p><strong>Задача:</strong> собрать услуги и информацию о специалисте на одном сайте.</p><p><strong>Результат:</strong> один адрес для отправки клиенту.</p></article>
      <article><div class="case-preview case-two"><span>Consulting</span></div><h3>Сайт частного специалиста</h3><p><strong>Задача:</strong> рассказать о подходе, опыте и формате работы.</p><p><strong>Результат:</strong> сайт запущен на собственном домене.</p></article>
    </div>
    <p class="complex-note">Делаем и сложные системы — например, веб-платформы и внутренние сервисы.</p>
  </section>

  <section class="section testimonial-section">
    <blockquote>«Я давно мечтала о своём сайте, но постоянно откладывала — казалось, что придётся самой разбираться во множестве технических деталей. В итоге всё получилось намного проще. Где-то помогли посмотреть на проект немного со стороны. Сейчас я с удовольствием отправляю ссылку клиентам».</blockquote>
    <cite>Клиент, сайт частного специалиста · отзыв опубликован анонимно по просьбе клиента</cite>
  </section>

  <section class="section" id="faq"><div class="section-heading"><span class="eyebrow">Вопросы и ответы</span><h2>FAQ</h2></div><div class="faq-list">{faq_html}</div></section>

  <section class="section contact-section" id="contact">
    <div class="contact-copy"><span class="eyebrow">Обсудим задачу письменно</span><h2>Расскажите, чем вы занимаетесь — подберём формат и назовём стоимость</h2><p>Ответим на указанный e-mail с понятным предложением по формату, сроку и стоимости.</p></div>
    {callback_form()}
  </section>
</main>"""
    return shell("Создание сайтов | Лендинг за 3 дня — " + COMPANY,
                "Сделаем сайт или лендинг для бизнеса и специалистов. Срок от 3 дней, оплата после готовности.",
                "/", body, faq)


def simple_page(slug, title, intro, content):
    body = f'<main id="main"><section class="legal-page"><span class="eyebrow">{escape(slug)}</span><h1>{escape(title)}</h1><p class="lead">{escape(intro)}</p>{content}</section></main>'
    return shell(f"{title} — {COMPANY}", intro, f"/{slug}/", body)


def generate():
    (ROOT/"assets").mkdir(exist_ok=True)
    logo = ROOT/"SIGNAL Dept — основной логотип.svg"
    if logo.exists():
        (ROOT/"assets/logo.svg").write_text(logo.read_text(encoding="utf-8"), encoding="utf-8")

    (ROOT/"index.html").write_text(home(), encoding="utf-8")
    for slug in ("sozdanie-sajtov", "leniding", "mnogostranichnyj-sajt", "cases", "blog", "datenschutzerklarung", "impressum", "cookies"):
        (ROOT/slug).mkdir(parents=True, exist_ok=True)

    (ROOT/"sozdanie-sajtov/index.html").write_text(simple_page("sozdanie-sajtov", "Создание сайтов",
        "Сайты для бизнеса и специалистов.",
        '<h2>Лендинг за 3 дня или многостраничный сайт за 5 дней</h2><p>Обсуждаем задачу, составляем ТЗ вместе, фиксируем стоимость и срок до начала работ.</p><a class="button button-primary" href="/#contact">Обсудить проект →</a>'), encoding="utf-8")
    (ROOT/"leniding/index.html").write_text(simple_page("leniding", "Лендинг для бизнеса",
        "Одна понятная страница с услугами, доверием и кнопкой связи.",
        '<h2>Что входит</h2><ul><li>Структура и тексты</li><li>Дизайн</li><li>Адаптация для мобильных и компьютеров</li><li>Передача готовых файлов</li></ul><a class="button button-primary" href="/#contact">Заказать лендинг →</a>'), encoding="utf-8")
    (ROOT/"mnogostranichnyj-sajt/index.html").write_text(simple_page("mnogostranichnyj-sajt", "Многостраничный сайт",
        "Отдельные страницы для основных услуг и направлений.",
        '<h2>Подходит для</h2><p>Нескольких услуг, частного специалиста или компании с отдельными направлениями.</p><a class="button button-primary" href="/#contact">Обсудить сайт →</a>'), encoding="utf-8")
    (ROOT/"cases/index.html").write_text(simple_page("cases", "Кейсы",
        "Примеры работ публикуются только с разрешения владельцев.",
        '<div class="empty-state">Пока нет подтверждённых реальных кейсов с разрешением на публикацию.</div>'), encoding="utf-8")
    (ROOT/"blog/index.html").write_text(simple_page("blog", "Блог",
        "Материалы для бизнеса и специалистов.",
        '<article><h2>Сколько стоит сайт</h2><p>Цена зависит от состава страниц, функций, интеграций и контента.</p></article><article><h2>Лендинг или многостраничный сайт — что выбрать</h2><p>Одна услуга обычно лучше реализуется лендингом, а несколько направлений — многостраничным сайтом.</p></article>'), encoding="utf-8")
    (ROOT/"datenschutzerklarung/index.html").write_text(simple_page("datenschutzerklarung", "Политика конфиденциальности / Datenschutzerklärung",
        "Обработка персональных данных при работе с формой обратной связи.",
        '<h2>Ответственный оператор</h2><p>Исполнитель: [ФИО, статус, адрес]. Контакт для обращений: ' + EMAIL + '.</p><h2>Какие данные собираются</h2><p>E-mail-адрес, необязательная ссылка на сайт и время отправки заявки.</p><h2>Цель и правовое основание</h2><p>Данные используются для ответа на заявку и обсуждения проекта. Правовое основание — согласие согласно Art. 6 Abs. 1 lit. a DSGVO.</p><h2>Чекбокс согласия</h2><p>Согласие добровольное, не предустановлено и может быть отозвано путём обращения по e-mail.</p><h2>Права пользователей</h2><p>Доступ, исправление, удаление, ограничение обработки, переносимость и возражение согласно Art. 15–21 DSGVO. Жалоба может быть подана в надзорный орган по месту нахождения пользователя.</p><h2>Получатели и хранение</h2><p>Получатели и срок хранения должны быть дополнены после выбора хостинг-провайдера, почтового сервиса и аналитики.</p>'), encoding="utf-8")
    (ROOT/"impressum/index.html").write_text(simple_page("impressum", "Impressum",
        "Обязательные сведения исполнителя.",
        '<p>[Название компании или ФИО владельца]</p><p>[Улица, дом, индекс, город]</p><p>Телефон: [Телефон]<br>E-mail: ' + EMAIL + '</p><p>Управляющий/владелец: [ФИО]<br>Правовая форма: [например, Einzelunternehmer / GmbH]</p><p>USt-IdNr.: [при наличии]</p><p>Ответственный за содержание: [ФИО, адрес]</p>'), encoding="utf-8")
    (ROOT/"cookies/index.html").write_text(simple_page("cookies", "Cookie-Einstellungen",
        "Управление необязательными cookie.",
        '<p>Необходимые cookie не требуют согласия. Аналитика и маркетинг должны включаться отдельно после принятия пользователем.</p><div class="cookie-settings-static"><button type="button" data-cookie="reject">Отклонить всё</button><button type="button" data-cookie="accept">Принять всё</button></div>'), encoding="utf-8")

    (ROOT/"404.html").write_text(shell("Страница не найдена", "Ошибка 404", "/404.html", '<main id="main"><section class="not-found"><span class="eyebrow">404</span><h1>Такой страницы нет</h1><a class="button button-primary" href="/">На главную →</a></section></main>'), encoding="utf-8")
    (ROOT/"robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: /sitemap.xml\n", encoding="utf-8")
    pages = ["", "sozdanie-sajtov/", "leniding/", "mnogostranichnyj-sajt/", "cases/", "blog/", "datenschutzerklarung/", "impressum/", "cookies/"]
    base_url = "https://signal-dept-production.up.railway.app"
    (ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{escape(base_url + '/' + p)}</loc></url>\n" for p in pages) + "</urlset>", encoding="utf-8")
    (ROOT/"llms.txt").write_text(f"""# {COMPANY}

Создание сайтов для бизнеса и специалистов.

## Услуги
- Лендинг за 3 дня
- Многостраничный сайт за 5 дней
- Сайты для частных специалистов
- Веб-платформы и внутренние сервисы
- ИИ-автоматизация

## Контакт
E-mail: {EMAIL}
Phone: {PHONE}

## Правовые страницы
- /impressum/
- /datenschutzerklarung/
- /cookies/
""", encoding="utf-8")


if __name__ == "__main__":
    generate()
