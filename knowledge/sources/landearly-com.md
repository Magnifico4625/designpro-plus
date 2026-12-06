# LandEarly — compact evidence note

- Source ID: `landearly-com`
- URL: https://www.landearly.com/
- Captured: 2026-07-19
- Reviewed: 2026-07-19
- Full report SHA-256: `ab889181d3dbc78da8221553b30145d0470c67c6452c3d4bdf6edf5764f724c5`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

LandEarly заслуживает включения в библиотеку как сильный пример category-native consumer AI. Сайт не объясняет поиск работы через абстрактный «AI assistant», а строит весь визуальный язык из вакансий, свежести публикации, match score, ATS, резюме, cover letter, статуса заявки, интервью, оффера, реферала и зарплатного диапазона.

Лучшее решение — отдельная trust-архитектура. Четыре обещания «никогда» связаны с конкретным enforcement-механизмом: anti-fabrication gate, CAPTCHA pause, metadata-only inbox access и application caps. Это гораздо сильнее обычного ряда security badges.

Однако доказательная и договорная целостность слабее визуальной. На разных маршрутах расходятся:

- review-before-send и hands-off auto-submit;
- monthly/three-month, monthly/weekly и monthly-only billing;
- данные и процессоры, описанные Trust, Privacy и award record;
- реальные product states и не обозначенные static simulations.

Сайт силён как дизайн и как модель объяснения consequential automation, но пока не является образцом единого promise contract.

## 10. Сильные решения

### Category-native signal system

Каждая глава использует узнаваемые объекты поиска работы. Если удалить бренд, продукт всё равно считывается.

### Outcome polarity in the hero

Headline противопоставляет vanity activity и реальный outcome; цвет несёт смысл, а не просто украшает слово.

### Governed Autopilot explanation

Сайт называет auto-submit, borderline approval, hands-off и undo window; Trust добавляет CAPTCHA pause, caps и data boundaries.

### Mechanism-backed hard limits

Страница Trust связывает каждое обещание с кодовым ограничением и описывает, что хранится. Это новый reusable pattern.

### DOM-built cross-surface proof

Dashboard, referral card, phone feed и comparison остаются резкими и перестраиваются без тяжёлых raster assets.

### Strong external award trace

Badge ведёт на конкретную запись с датой, score, juror count, self-submission и creator attribution. Это позволяет оценивать award, а не просто верить значку.

## 11. Слабые решения и риски

### Promise-contract contradictions

Homepage допускает fully hands-off Autopilot; Terms возлагают на пользователя обязанность review до отправки. FAQ также переключается между review-first и мгновенной подачей.

Pricing предлагает monthly и three-month; FAQ говорит monthly or weekly; Terms — только monthly.

### Unlabelled simulated UI

Faire, Notion, HubSpot, Linear, salaries, 94% match, timestamps и applying states выглядят как реальные продуктовые записи, но не маркированы sample/simulated.

### Unsupported scale and outcome claims

Не найдено методологии для:

- 750,000+ users;
- 20+ hours saved weekly;
- 10M+ jobs;
- recruiter review within 24–48 hours;
- majority ATS coverage;
- user outcomes.

### Social proof without routes

Testimonials имеют имена и outcome labels, но не имеют внешней ссылки, даты, cohort или объяснения сбора. Company logos не раскрывают, являются ли это работодатели пользователей, интеграции или клиенты.

### Trust/Privacy mismatch

Trust описывает email metadata, stored submission screenshots и token purge. Privacy этого не перечисляет и называет только Neon, Stripe, Google OAuth и Vercel. Award record добавляет другие technology/vendor claims, но является self-submitted и не заменяет политику.

### Award affiliation risk

Запись подтверждает Site of the Month, 9.0/10, одного juror и self-submission. Одновременно LandEarly credited to Higglo Digital, а footer awarding site говорит, что он построен Higglo Digital. Материальная связь awarding body и project creator должна быть видимой рядом с badge.

### Mobile data and length

Comparison скрывает половину колонок без affordance; мобильная история превышает 18k px.

## 14. Reusable patterns

### `mechanism-backed-hard-limit-ledger`

Для consequential automation:

1. назвать конечный список «мы никогда не»;
2. каждому обещанию сопоставить enforcement point;
3. показать stop/pause/reject state;
4. раскрыть data stored/not stored;
5. связать ограничение с продуктовой сценой и legal record;
6. указать owner, audit и failure behavior.

### `guardrail-first-autonomy-story`

LandEarly подтверждает паттерн во втором продуктовом домене: user strategy → autonomous action → threshold/approval → undo/pause → evidence → trust limits.

### `category-native-dom-proof-system`

Использовать DOM scenes как единый responsive язык, но маркировать каждую точную запись как live/sample/simulated/static.

## 15. Не копировать

Не переносить:

- LandEarly name и logo;
- headline;
- exact mint palette;
- product/company names в mockups;
- testimonials;
- pricing и application limits;
- job counts;
- trust formulations;
- award badges;
- phone scene;
- referral people;
- proprietary copy и automation promises.

Можно переносить абстракции: category-native signals, hard-limit ledger, governed autonomy, DOM proof, outcome polarity и reduced-motion completeness.

## 16. Уроки для будущего плагина DesignPro+

### Новый паттерн: `mechanism-backed-hard-limit-ledger`

Trust нельзя генерировать как ряд замков и слов secure. Плагин должен сначала запросить hard limits и enforcement evidence, а затем проектировать trust route.

### Новое правило: `safety-claim-needs-enforcement-mechanism`

Каждый `never`, `secure`, `private`, `no fabrication`, `no spam` обязан иметь:

- enforcement point;
- trigger;
- blocked action;
- user-visible state;
- override policy;
- audit/evidence;
- data owner;
- legal match.

### Расширение `legal-conditions-are-content-architecture`

Нужна единая promise matrix:

`claim → homepage → feature → FAQ → pricing → product behavior → Trust → Privacy → Terms`.

Плагин должен блокировать launch, если billing cadence, automation depth, review responsibility, data inventory или cancellation различаются.

### Расширение award provenance

Помимо award body/year/category/result хранить:

- self-submitted;
- juror count;
- relationship between creator and awarding body;
- paid nomination;
- exact recipient;
- reviewed date.

### Family-shell originality audit

LandEarly и Outlink показывают, что одна композиционная система может обслуживать разные продукты. DesignPro+ должен оценивать:

- shell similarity;
- category-native substitution;
- unique information architecture;
- unique product states;
- whether the result remains legible after brand copy is removed.

Одинаковая типографика и геометрия допустимы, если продуктовая логика действительно меняет страницу. Простая замена синего на зелёный — нет.

## 17. Источники и ограничения

Источники:

- https://www.landearly.com/
- https://www.landearly.com/trust
- https://www.landearly.com/features/ai-apply
- https://www.landearly.com/privacy
- https://www.landearly.com/terms
- linked Web Design Awards record

Инструменты:

- live browser inspection;
- desktop/mobile screenshots;
- DOM snapshot;
- computed style and CSS rule audit;
- route/legal comparison;
- local cloner research workspace.

Ограничения:

- аккаунт не создавался;
- заявки и формы не отправлялись;
- authenticated app, inbox, ATS and Autopilot не проверялись;
- claims и testimonials не подтверждены независимо;
- vendor processing не проверялся по network;
- reduced motion подтверждён CSS-контрактом, но не отдельной pre-load media emulation;
- full-page browser stitch ошибочно повторил sticky hero и исключён из нормализованных evidence;
- mobile menu был визуально зафиксирован как collapsed trigger, но полный keyboard dialog audit не завершён;
- внешний award record self-submitted и связан со студией, поэтому считается provenance evidence, а не независимым quality proof.
