# Outlink AI — compact evidence note

- Source ID: `outlinkai-com`
- URL: https://www.outlinkai.com/
- Captured: 2026-07-18
- Reviewed: 2026-07-18
- Full report SHA-256: `b5e065c6e3b885b46e39c2dce5bd81ccac44bfc9178aec4e9e9b314c54a7b84a`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения в библиотеку прежде всего как сильный пример объяснения agentic-продукта без чат-ботного клише. Он превращает абстрактное «AI работает сам» в видимую систему:

1. пользователь задаёт стратегию и guardrails;
2. семь действий образуют конечный цикл;
3. каждому крупному действию соответствует интерфейсная сцена;
4. approval и escalation описаны отдельно;
5. pricing, FAQ, Terms и Privacy продолжают ту же модель контроля.

Визуально это очень цельный, хорошо адаптированный и сравнительно недорогой в реализации SaaS-сайт. Его индивидуальность создают не эффекты, а предметный словарь: authority, DR, inbox health, spam/PBN, Qwoted, Search Console, reply handling и live placements.

Главное ограничение принципиально: почти все продуктовые доказательства — нарисованные DOM-макеты с точными датами, метриками и издательскими названиями, но без маркировки `demo` или `simulated`. Публичных клиентских кейсов, отзывов и проверяемых placement records нет. Поэтому сайт силён как дизайн-система и объясняющая архитектура, но не как зрелая доказательная воронка.

## 10. Сильные решения

### Guardrail-first autonomy

Автономность начинается не с эффектной фразы, а с описания того, что задаёт пользователь: strategy, tone, volume, topics, approvals, spend, inbox limits и escalation. Это делает agentic-продукт понятнее и безопаснее.

### Конечный operating loop

Discover → Qualify → Personalize → Send → Follow up → Handle reply → Verify превращает широкое обещание в запоминаемую модель. Фраза «Verify feeds the next cycle» объясняет накопительный эффект без абстрактной AI-магии.

### DOM-built interface proof

Интерфейсные сцены собраны из семантически читаемого DOM, а не из широких PNG. Благодаря этому они остаются чёткими и адаптируются на мобильном.

### Category-native coherence

Один словарь проходит через hero, интерфейс, comparison, pricing, FAQ и Terms. Названия тарифных ограничений продолжают продуктовую модель, а не являются случайным feature list.

### Governed pricing

Card required, day-three charge, cancellation, plan limits и отсутствие гарантированных результатов не спрятаны только в Terms.

### Хорошая базовая доступность

Нативный FAQ, `aria-pressed` в pricing, семантический mobile dialog, focus return и reduced-motion показывают, что accessibility заложена в primitives.

### Проверяемая award provenance

Обе award-карточки ведут на конкретную внешнюю запись. Она подтверждает Site of the Month / Winner, дату, автора и оценку, одновременно раскрывая self-submission и одного juror.

## 11. Слабые решения и риски

### Необозначенные simulated data

Weekly digest выглядит как live product state и показывает:

- Jun 8–14, 2026;
- 5 live links;
- 214 qualified prospects;
- 31 replies;
- DR 71;
- TechCrunch-style roundup;
- Forbes Qwoted item;
- live, negotiating, awaiting journalist и sent.

На публичной странице не найдено слов `demo`, `sample`, `illustrative` или `simulated`. Для холодного запуска это особенно рискованно.

### Нет customer/outcome proof

Нет:

- клиентских логотипов с контекстом;
- отзывов;
- кейсов;
- опубликованного placement registry;
- методологии для чисел;
- доказательства, что показанные состояния получены продуктом.

Фразы “in-house teams choose Outlink” и “early customers” поэтому нельзя считать proof.

### Название Qwoted auto-apply не совпадает с границей действия

Детальная страница говорит, что ничего не отправляется автоматически: AI сопоставляет и пишет черновик, пользователь проверяет и вручную делает one-click submit на Qwoted. Название “auto-apply” и announcement “is live” обещают более глубокую автоматизацию.

### Статический operational status

Зелёный “All systems operational” выглядит как live-сигнал. Связанная страница сообщает, что автоматического uptime board нет, а статус статически поддерживается для cold launch.

### Неподтверждённые точные метрики

`24/7`, `~2 min`, `DR 80+ typical`, точные digest counts и comparison не имеют видимого источника, периода или методологии.

### Слабая мобильная таблица

Скрытые колонки невозможно обнаружить или прокрутить с клавиатуры через сам контейнер.

### Registration без immediate legal context

Форма регистрации имеет хорошие labels, но рядом с созданием аккаунта нет ссылок Privacy и Terms.

### Consent остаётся неопределённым

Google Analytics загружается, но consent interface во время исследования не наблюдался. Cookies и storage намеренно не инспектировались, поэтому фактическое состояние трекинга не утверждается.

### Длинная мобильная история

16008 px — значительная длина. Sticky-menu с якорями снижает риск, но пользователь всё равно должен проходить большие последовательные главы.

## 14. Reusable patterns

### `guardrail-first-autonomy-story`

Показывать agentic-продукт как управляемую систему:

1. стратегия и limits пользователя;
2. конечный action loop;
3. интерфейсный proof для ключевых шагов;
4. approval и escalation states;
5. integrations и permission boundaries;
6. digest/log;
7. legal и safety constraints.

Паттерн запрещён, если команда не может показать failure states, human decisions и честно обозначенные demo data.

### `scroll-staged-editorial-reveal`

Поддержать длинную статическую историю лёгким reveal, сохранив полностью читаемое default и reduced-motion состояние.

### `polarity-switch-cta`

Инвертировать светлую страницу в тёмную системную главу перед единственной финальной CTA.

### `responsive-dom-product-scene`

Собирать ключевые product scenes из responsive DOM и role-based tokens, когда интерфейсное содержание должно адаптироваться лучше, чем широкий screenshot. Любые simulated values должны иметь явную маркировку.

### `throughput-based-plan-ladder`

Если engine одинаков на платных планах, менять не произвольный feature count, а throughput, inboxes, concurrency и spend limits.

## 15. Не копировать

Не переносить:

- логотип и имя Outlink AI;
- тексты и pricing;
- точную семишаговую терминологию;
- mock-домены и издательские названия;
- Qwoted-айдентику;
- award badges;
- конкретную форму weekly digest;
- exact palette и CTA;
- формулировки compliance;
- claims о Google, link building или редакционных размещениях.

Особенно нельзя использовать точные demo-метрики или чужие publisher names как доказательство другого продукта.

Разрешён перенос абстрактных принципов:

- guardrails before autonomy;
- finite loop;
- UI evidence per consequential stage;
- mono operational layer;
- explicit pricing limits;
- semantic mobile dialog;
- reduced-motion static completeness.

## 16. Уроки для будущего плагина DesignPro+

### Новое правило: `live-looking-product-evidence-needs-state-disclosure`

Любой dashboard, status chip, датированный metric, publisher record или placement state должен указывать:

- `live`, `sample`, `simulated` или `static`;
- source;
- freshness;
- owner;
- last reviewed;
- что пользователь может проверить.

Live-looking интерфейс нельзя считать proof только потому, что он убедительно нарисован.

### Новое правило: `automation-label-must-match-human-boundary`

Название функции обязано совпадать с фактической границей:

- AI обнаруживает;
- AI сопоставляет;
- AI пишет;
- AI отправляет;
- AI ведёт переговоры;
- человек проверяет;
- человек подтверждает;
- внешняя система завершает действие.

Если отправка требует человека, “auto-apply” нельзя использовать без явного уточнения.

### Новое правило: `horizontal-mobile-data-needs-scroll-affordance`

Широкая мобильная таблица должна иметь:

- видимую подсказку, что есть ещё колонки;
- focusable scroll region;
- accessible name;
- keyboard scrolling;
- сохранение row/column context;
- при необходимости card или selector alternative.

### Новое правило для maturity award evidence

Конкретная внешняя запись Outlink подтверждает, что award может быть честным trust layer. Но плагин должен хранить также:

- self-submitted или editorially discovered;
- juror count;
- score;
- award body;
- category;
- year;
- winning project.

### Новый паттерн: `guardrail-first-autonomy-story`

Для agentic-продуктов начинать дизайн не с персонажа AI и не с градиента, а с карты:

`actor → permission → action → evidence → escalation → result → failure`.

Из неё уже выводятся IA, интерфейсные сцены, типографические роли, pricing и motion.

### Обновление implementation profile

Для подобных страниц React/CSS достаточно. Motion-библиотека не является обязательным признаком премиального результата. Главные ресурсы следует направить в:

- responsive product scenes;
- evidence labels;
- accessible comparisons;
- content governance;
- real proof.

### Coherence audit

Этот сайт показывает, что category-native content способен сделать типовую SaaS-геометрию индивидуальной. DesignPro+ должен отдельно оценивать:

- visual originality;
- category specificity;
- evidence authenticity;
- system coherence.

Высокая coherence не должна повышать authenticity автоматически.

## 17. Источники и ограничения

Источники:

- https://www.outlinkai.com/
- https://www.outlinkai.com/product
- https://www.outlinkai.com/qwoted-auto-apply
- https://www.outlinkai.com/pricing
- https://www.outlinkai.com/register?plan=growth
- https://www.outlinkai.com/about
- https://www.outlinkai.com/partners
- https://www.outlinkai.com/contact
- https://www.outlinkai.com/status
- https://www.outlinkai.com/legal/privacy
- https://www.outlinkai.com/legal/terms
- внешний Web Design Awards record, связанный с footer badges

Инструменты:

- живой browser inspection;
- DOM и computed-style audit;
- desktop/mobile screenshots;
- keyboard interaction;
- CSS rule inspection;
- route and legal-content audit;
- local cloner research workspace.

Ограничения:

- аккаунт не создавался;
- формы не отправлялись;
- карта не вводилась;
- OAuth не запускался;
- authenticated product не проверялся;
- cookie/storage state не инспектировался;
- Search Console, Qwoted, inbox и placement behavior не подтверждены;
- customer outcomes и deliverability не проверены независимо;
- reduced-motion подтверждён CSS-контрактом, но браузерный viewport-инструмент не предоставлял отдельную pre-load media emulation;
- full-page capture не использовался как primary evidence из-за IntersectionObserver reveals;
- один ошибочно рассчитанный сырой screenshot оставлен только в worktree и исключён из нормализованной библиотеки.
