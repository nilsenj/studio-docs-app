"""Writes the English and Ukrainian pages. Run: python build.py"""
from html import escape
from pathlib import Path

BASE = 'https://nilsenj.github.io/studio-docs-app/'
PLAY = 'https://play.google.com/store/apps/details?id=work.studion.studio_docs.retail&referrer=utm_source%3Dwebsite%26utm_medium%3Dorganic%26utm_campaign%3Dsite'
MICROSOFT = 'https://apps.microsoft.com/detail/9N24XC2WT2M2?cid=website_site'

EN = dict(
    lang='en', path='', other='uk/', other_name='Українська', other_lang='uk', up='',
    title='Studio Docs: sign, fill in and edit PDFs offline',
    description='A PDF editor for Windows and Android. Sign, fill in forms, edit the original text and pictures, and use planners. Works offline, no account, one payment.',
    skip='Skip to content', what='What it does', questions='Questions',
    h1='Sign a PDF without printing it',
    intro='Studio Docs is a PDF editor for Windows and Android. It works offline, needs no account, and you pay for it once.',
    win='Get it for Windows', android='Get it for Android',
    fine='From the Microsoft Store and Google Play. Each store sells its own version.',
    sheet='Service agreement',
    terms=['The designer makes a brand identity and a website.', 'Work starts on 4 January 2027.', 'The fee is paid in three equal parts.'],
    sign='Sign here', client='Client', typelabel='Or type your name', clear='Clear',
    note='Try it with a mouse or a finger. Your signature stays in this page and is not sent anywhere.',
    pad='Signature box. You can also type your name in the field below.',
    forms='Fill in the form that came with the PDF',
    forms_p='Type into its own fields, press Tab for the next one, tick boxes, choose from lists and sign where it asks. The result opens as a normal PDF for anyone you send it to.',
    forms_alt='Studio Docs on Windows with a supplier form open and a list of countries showing',
    text='Correct a mistake in the original text',
    text_p='“Work starts on 4 <mark>Janary</mark>.” Tap the line, fix the word, and the PDF itself changes. You do not cover it with a white box, and you do not need the Word file.',
    text_alt='The dialog that edits a line of the original PDF text',
    move='Move the picture, or swap it',
    move_p='Tap a photo, a logo or a line of text that is already in the PDF. Drag it, pull the corner to resize it, delete it, or put your own picture in its place. You can add photos and logos too.',
    move_alt='A property flyer open in Studio Docs on Windows with its photo selected and resized',
    plan='Write in a planner that works like one',
    plan_p='Tap a month and the planner opens it, because links inside the PDF work. Write with a pen or a finger, highlight, add notes and bookmarks, and search every page.',
    plan_alt='A 2027 planner on an Android tablet with highlighting and handwriting',
    phone='The same tools on your phone',
    phone_p='The tools sit at the bottom, within reach of your thumb. Open a PDF from email or a messenger with Share, sign it, and send the copy back.',
    phone_alts=['Documents on a phone, shown with their covers', 'A signed form on a phone', 'Search in a PDF on a phone'],
    more='It also does this',
    more_items=['Combines several PDFs into one', 'Turns photos of receipts or papers into a PDF', 'Reorders, rotates, removes and extracts pages', 'Adds shapes, dates, page numbers and stamps such as Approved', 'Keeps a signature for the next document', 'Lists everything you changed before you save', 'Opens several documents in tabs', 'Runs in 10 languages, including English and Ukrainian'],
    less='It does not do this',
    less_items=['Recognise text in scans. You can sign and write on a scan, but not edit its words.', 'Certificate signatures. Your signature is visible ink on the page.', 'Convert PDFs to Word or Excel.', 'Real-time work by several people in one file.'],
    faq=[
        ('Does it change my original file?', 'No. You always save a separate copy, and the original stays as it was.'),
        ('Where do my documents go?', 'Nowhere. They stay on your device. The app has no account, no ads and no server of ours behind it.'),
        ('Is it a subscription?', 'No. You pay once in the store, and the store shows the price for your country. Windows and Android are bought separately.'),
        ('Will a drawn signature be accepted?', 'It depends on the document and the country. Many everyday forms and agreements accept one. If you are asked for a qualified or certificate signature, you need a service that issues those.'),
        ('What does it run on?', 'Windows 10 (version 1809) and Windows 11 on 64-bit Intel and AMD PCs, and Android 7 or later on phones and tablets.'),
    ],
    end='Have a PDF waiting for your signature?', end_p='Sign it, save a copy and send it back.',
    privacy='Privacy', contact='Contact',
    pt='Privacy policy',
    pd='What Studio Docs keeps on your device and what it does not collect.',
    pp=[
        ('', 'Studio Docs is published by Ivan Nikolenko at Studio N. For privacy questions, write to <a href="mailto:hello@studio-n.work">hello@studio-n.work</a>.'),
        ('Documents and signatures', 'Studio Docs opens, signs and edits PDFs on your device. Recent file references, editing drafts, preferences and saved signatures stay on the device. The app does not collect or share user data. When you export a PDF, you choose where it goes. If you choose a cloud storage provider in the system file picker, that provider handles the copy under its own privacy policy.'),
        ('Keeping and deleting', 'Drafts and saved signatures stay on the device until you remove them. Clearing recent files also deletes the drafts. Passwords typed into PDF form fields are never written to a draft. On Android, app data is left out of backups and device transfer, and clearing the app’s storage removes drafts, preferences and saved signatures. Copies you exported stay where you saved them.'),
        ('Accounts, ads and purchases', 'Studio Docs has no accounts and no advertising. Google Play and the Microsoft Store handle purchase and installation information under their own privacy policies.'),
        ('This website', 'The site sets no cookies and has no analytics. A signature you draw on the front page stays in your browser. GitHub hosts the site and may log visits under its own privacy policy.'),
    ],
)
UK = dict(
    lang='uk', path='uk/', other='../', other_name='English', other_lang='en', up='../',
    title='Studio Docs: підписуйте, заповнюйте й редагуйте PDF без інтернету',
    description='Редактор PDF для Windows і Android. Підпис, форми, редагування тексту й картинок, планери. Без інтернету, без акаунта, одна оплата.',
    skip='До змісту', what='Що вміє', questions='Запитання',
    h1='Підписуйте PDF без друку',
    intro='Studio Docs — редактор PDF для Windows і Android. Працює без інтернету й без акаунта, а платите ви один раз.',
    win='Завантажити для Windows', android='Завантажити для Android',
    fine='У Microsoft Store і Google Play. Кожен магазин продає свою версію.',
    sheet='Договір про послуги',
    terms=['Дизайнер створює фірмовий стиль і сайт.', 'Робота починається 4 січня 2027 року.', 'Оплата вноситься трьома рівними частинами.'],
    sign='Підпишіть тут', client='Замовник', typelabel='Або введіть ім’я', clear='Стерти',
    note='Спробуйте мишкою або пальцем. Підпис лишається на цій сторінці й нікуди не надсилається.',
    pad='Поле для підпису. Можна також ввести ім’я в полі нижче.',
    forms='Заповнюйте форму, яка вже є в PDF',
    forms_p='Друкуйте в її власних полях, переходьте далі клавішею Tab, ставте позначки, обирайте зі списків і підписуйте там, де просять. Для отримувача це буде звичайний PDF.',
    forms_alt='Studio Docs на Windows: відкрита форма постачальника зі списком країн',
    text='Виправляйте помилки в самому тексті',
    text_p='«Work starts on 4 <mark>Janary</mark>.» Торкніться рядка, виправте слово, і зміниться сам PDF. Не треба заклеювати помилку білим прямокутником чи шукати файл Word.',
    text_alt='Вікно, у якому редагується рядок оригінального тексту PDF',
    move='Пересуньте картинку або замініть її',
    move_p='Торкніться фото, логотипа чи рядка, який уже є в PDF. Перетягніть, потягніть за ріжок, щоб змінити розмір, видаліть або поставте натомість свою картинку. Можна й додати нові фото та логотипи.',
    move_alt='Оголошення про продаж будинку в Studio Docs на Windows: фото виділене й зменшене',
    plan='Пишіть у планері, який справді працює',
    plan_p='Торкніться місяця, і планер його відкриє, бо посилання всередині PDF працюють. Пишіть стилусом або пальцем, виділяйте, додавайте нотатки й закладки, шукайте на всіх сторінках.',
    plan_alt='Планер на 2027 рік на планшеті Android із виділенням і рукописними позначками',
    phone='Ті самі інструменти в телефоні',
    phone_p='Інструменти внизу, щоб діставати великим пальцем. Відкрийте PDF із пошти чи месенджера через «Поділитися», підпишіть і надішліть копію назад.',
    phone_alts=['Документи в телефоні з обкладинками', 'Підписана форма в телефоні', 'Пошук у PDF у телефоні'],
    more='А ще він',
    more_items=['Об’єднує кілька PDF в один', 'Робить PDF з фото чеків чи паперів', 'Переставляє, повертає, вилучає й витягує сторінки', 'Додає фігури, дати, номери сторінок і штампи, як-от «Затверджено»', 'Зберігає підпис для наступного документа', 'Показує список усіх змін перед збереженням', 'Відкриває кілька документів у вкладках', 'Має 10 мов інтерфейсу, зокрема українську'],
    less='Чого він не робить',
    less_items=['Не розпізнає текст у сканах. Скан можна підписати й писати на ньому, але не редагувати його слова.', 'Не накладає КЕП. Ваш підпис — це видиме чорнило на сторінці.', 'Не перетворює PDF на Word чи Excel.', 'Не дає кільком людям працювати в одному файлі одночасно.'],
    faq=[
        ('Чи зміниться мій оригінальний файл?', 'Ні. Ви завжди зберігаєте окрему копію, а оригінал лишається таким, як був.'),
        ('Куди потрапляють мої документи?', 'Нікуди. Вони лишаються на вашому пристрої. У застосунку немає акаунта, реклами й нашого сервера.'),
        ('Це підписка?', 'Ні. Ви платите один раз у магазині, і він покаже ціну для вашої країни. Версії для Windows і Android купуються окремо.'),
        ('Чи приймуть намальований підпис?', 'Залежить від документа й країни. Для багатьох щоденних форм і домовленостей його досить. Якщо просять КЕП («Дія.Підпис» тощо), потрібен саме такий сервіс.'),
        ('На чому він працює?', 'Windows 10 (версія 1809) і Windows 11 на 64-бітних комп’ютерах з Intel або AMD, а також Android 7 і новіші, на телефонах і планшетах.'),
    ],
    end='Чекає PDF на підпис?', end_p='Підпишіть, збережіть копію й надішліть назад.',
    privacy='Приватність', contact='Написати нам',
    pt='Політика приватності',
    pd='Що Studio Docs зберігає на вашому пристрої і чого не збирає.',
    pp=[
        ('', 'Studio Docs випускає Іван Ніколенко, Studio N. Із питаннями про приватність пишіть на <a href="mailto:hello@studio-n.work">hello@studio-n.work</a>.'),
        ('Документи й підписи', 'Studio Docs відкриває, підписує й редагує PDF на вашому пристрої. Список недавніх файлів, чернетки, налаштування й збережені підписи лишаються на пристрої. Застосунок не збирає й не передає даних користувача. Коли ви експортуєте PDF, ви самі обираєте, куди його зберегти. Якщо це хмарне сховище, копію обробляє його власник за своєю політикою приватності.'),
        ('Зберігання й видалення', 'Чернетки й підписи лишаються на пристрої, доки ви їх не видалите. Очищення недавніх файлів видаляє й чернетки. Паролі, введені в полях форм PDF, у чернетку не записуються. На Android дані застосунку не потрапляють у резервні копії та перенесення на інший пристрій, а очищення сховища застосунку видаляє чернетки, налаштування й підписи. Експортовані копії лишаються там, куди ви їх зберегли.'),
        ('Акаунти, реклама й покупки', 'У Studio Docs немає акаунтів і реклами. Дані про покупку й встановлення обробляють Google Play і Microsoft Store за своїми політиками приватності.'),
        ('Цей сайт', 'Сайт не використовує cookie й аналітики. Підпис, намальований на головній сторінці, лишається у вашому браузері. Сайт розміщено на GitHub, який може вести журнал відвідувань за своєю політикою приватності.'),
    ],
)


def head(t, page, title, description, extra=''):
    url = BASE + t['path'] + page
    links = ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}{page}">' for l, p in (('en', ''), ('uk', 'uk/'), ('x-default', '')))
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{url}">
{links}
<link rel="icon" href="{t['up']}img/icon.png">
<link rel="stylesheet" href="{t['up']}style.css">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{BASE}img/share-{t['lang']}.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17508f">
{extra}</head>
<body>
<a class="skip" href="#content">{t['skip']}</a>
'''


def bar(t, page):
    home = './' if not page else './'
    other = t['other'] + page
    return f'''<header class="in bar"><a class="name" href="{home}"><img src="{t['up']}img/icon.png" alt="" width="36" height="36">Studio Docs</a>
<a href="{home}#what">{t['what']}</a><a href="{home}#questions">{t['questions']}</a><a href="{other or './'}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_name']}</a></header>'''


def footer(t):
    return f'''<footer class="in"><span>© 2026 Ivan Nikolenko, Studio N</span><a href="privacy.html">{t['privacy']}</a><a href="mailto:hello@studio-n.work">{t['contact']}</a></footer>
'''


def stores(t):
    return f'<div class="stores"><a href="{MICROSOFT}">{t["win"]}</a><a href="{escape(PLAY)}">{t["android"]}</a></div>'


def items(values):
    return ''.join(f'<li>{v}</li>' for v in values)


def front(t):
    img = t['up'] + 'img/'
    phones = ''.join(f'<figure><img src="{img}{n}.webp" alt="{escape(a)}" width="540" height="1200" loading="lazy"></figure>' for n, a in zip(('phone-signed', 'phone-library', 'phone-search'), t['phone_alts'][1:2] + t['phone_alts'][:1] + t['phone_alts'][2:]))
    faq = ''.join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in t['faq'])
    return head(t, '', t['title'], t['description']) + f'''<div class="desk">
{bar(t, '')}
<div class="in hero" id="content">
<div><h1>{t['h1']}</h1><p>{t['intro']}</p>{stores(t)}<p class="fine">{t['fine']}</p></div>
<div class="sheet">
<h2>{t['sheet']}</h2><ol>{items(t['terms'])}</ol>
<div class="sign"><span class="hint">{t['sign']}</span><span class="typed"></span><canvas role="img" aria-label="{escape(t['pad'])}"></canvas></div>
<div class="under"><span>{t['client']}</span><output></output></div>
<div class="tools"><label>{t['typelabel']}<input id="name" maxlength="40" autocomplete="off"></label><button type="button" id="clear">{t['clear']}</button></div>
<p class="note">{t['note']}</p>
</div>
</div>
</div>
<main>
<section class="in" id="what"><div class="lead"><h2>{t['forms']}</h2><p>{t['forms_p']}</p></div>
<img class="shot" src="{img}forms.webp" alt="{escape(t['forms_alt'])}" width="1600" height="900"></section>
<section class="in pair"><div><h2>{t['text']}</h2><p>{t['text_p']}</p></div><img src="{img}text.webp" alt="{escape(t['text_alt'])}" width="1400" height="788" loading="lazy"></section>
<section class="in"><div class="lead"><h2>{t['move']}</h2><p>{t['move_p']}</p></div>
<img class="shot" src="{img}move.webp" alt="{escape(t['move_alt'])}" width="1600" height="900" loading="lazy"></section>
<section class="in"><div class="lead"><h2>{t['plan']}</h2><p>{t['plan_p']}</p></div>
<img class="shot" src="{img}planner.webp" alt="{escape(t['plan_alt'])}" width="1440" height="900" loading="lazy"></section>
<div class="phones"><div class="in"><div><h2>{t['phone']}</h2><p>{t['phone_p']}</p></div>{phones}</div></div>
<section class="in lists"><div><h2>{t['more']}</h2><ul>{items(t['more_items'])}</ul></div><div><h2>{t['less']}</h2><ul>{items(t['less_items'])}</ul></div></section>
<section class="in faq" id="questions"><h2>{t['questions']}</h2><dl>{faq}</dl></section>
</main>
<div class="desk get"><div class="in"><h2>{t['end']}</h2><p>{t['end_p']}</p>{stores(t)}</div></div>
{footer(t)}<script src="{t['up']}sign.js"></script>
</body>
</html>
'''


def privacy(t):
    body = ''.join((f'<h2>{h}</h2>' if h else '') + f'<p>{p}</p>' for h, p in t['pp'])
    return head(t, 'privacy.html', f"{t['pt']} | Studio Docs", t['pd']) + f'''<div class="desk">{bar(t, 'privacy.html')}</div>
<main class="in text" id="content"><h1>{t['pt']}</h1>{body}</main>
{footer(t)}</body>
</html>
'''


root = Path(__file__).parent
for t in (EN, UK):
    (root / t['path'] / 'index.html').write_text(front(t), encoding='utf-8', newline='\n')
    (root / t['path'] / 'privacy.html').write_text(privacy(t), encoding='utf-8', newline='\n')
urls = ''.join(f'<url><loc>{BASE}{p}</loc></url>' for p in ('', 'uk/', 'privacy.html', 'uk/privacy.html'))
(root / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding='utf-8', newline='\n')
