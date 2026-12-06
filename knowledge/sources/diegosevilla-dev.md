# Diego Sevilla — compact evidence note

- Source ID: `diegosevilla-dev`
- URL: https://diegosevilla.dev/
- Captured: 2026-07-25
- Reviewed: 2026-07-25
- Full report SHA-256: `4b2374a62a62e426d7ea69a9a420ab6f4e4a955f2412eacbb708cf09107fdf7d`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения в библиотеку как выразительный, но контрастный референс. Его сильнейшая сторона — целостный авторский мир: светлые technical-blue поля, circuit paths, custom illustrations, WebGL/canvas, видео и очень длинные scroll-staged переходы буквально материализуют тезис о соединении инженерии и искусства. Сайт сам по себе демонстрирует creative-development capability лучше, чем обычный список технологий.

Но authored motion не превращается в полноценное портфолио-доказательство. На `/projects` существует только один проект `Piva Glass`, он отмечен `Under Construction`, а `See Project` не меняет URL и не открывает destination. `/awards` перечисляет награды без provenance links. Reduced-motion не останавливает autoplay, typewriter и четырехсекундные title animations. На нескольких маршрутах animated headings и paragraphs сохранялись как random-character строки и в visible DOM, и в accessibility snapshot. Поэтому сайт силен как environmental capability demonstration и одновременно полезен как контрпример замены целостности proof эффектной постановкой.

## 10. Сильные решения

1. **Позиционирование материализовано.** Engineering/art связка повторяется в copy, illustration, circuit language, motion и технической реализации, а не остается слоганом.
2. **Среда сама демонстрирует навык.** Canvas, WebGL, authored transitions и responsive scene building являются реальным proof creative-development capability.
3. **Сохранен семантический параллельный маршрут.** Основные biography, experience, skills, services и contact представлены HTML-контентом, а не только canvas-объектами.
4. **Убедительная mobile recomposition.** Очень длинная staged page превращается в линейный порядок без document-level horizontal overflow даже на 320 px.
5. **Хорошая базовая дисциплина изображений.** Из 60 homepage `img` ни один не потерял `alt`; около половины пустых alt в основном относятся к decorative circuitry/background art, а work-history images и technology marks обычно описаны.
6. **Ясный визуальный ритм.** Крупные синие headings, pale fields и technical line art удерживают связность на чрезвычайно длинной странице.

## 11. Слабые решения и риски

- Единственный проект unfinished, а `See Project` не открывает case destination.
- Project route не содержит problem, role, process, deliverables, testing, outcomes или attribution.
- Awards route перечисляет пять claim records без award-body links, work URLs, category evidence или внешней верификации.
- Reduced-motion не управляет autoplay, typewriter, split text и transitions.
- Autoplay media не имеет доступного pause/stop control.
- Random-character transition states попадают в видимый и доступный текст.
- WebGL context loss фиксировался четыре раза без обнаруженного static failure state.
- Video modal не предоставляет очевидный named close/focus contract.
- Mobile navigation не сообщает expanded state и не изолирует фон.
- Piva media не имеет достаточной semantic/project metadata, хотя work-history image alts в целом лучше.
- Contact form собирает first-party персональные данные без найденной Privacy/Legal policy.
- Optional phone code input не имеет связанного label; initial submit control одновременно показывает `Loading...` и `Submit`.
- Форма использует `method="get"`, `action="/contact"` и `novalidate`; отправка не выполнялась, поэтому фактическое поведение неизвестно.
- Cookie dialog повторно появлялся после route navigation даже после `Cookie diet`, что указывает на нестабильность rejection state в проверенной последовательности.
- Пустой blog, self-loop writing links и unfinished project ослабляют ощущение поддерживаемой экосистемы.

## 14. Reusable patterns

### Авторская техническая среда как capability proof

Когда medium совпадает с заявленным навыком, интерактивная сцена может демонстрировать способность лучше списка технологий. Требуются semantic parallel route, failure fallback и реальные project records, отделяющие демонстрацию ремесла от client outcomes.

### Светлая circuit-board visual language

Почти белые поля, pale technical layers, насыщенный синий и line-path geometry создают инженерный характер без темного terminal-клише. Прием переносим только как принцип; уникальные иллюстрации и сцены должны быть оригинальными.

### Биография как staged chapter tour

Последовательность «позиционирование → личность → опыт → skills → принципы → проекты → услуги → contact» может удерживать длинное повествование. Каждая глава обязана быть читаемой без анимации, а проектный вход должен вести к полноценному доказательству.

### Semantic parallel route для canvas

Canvas и WebGL могут расширять, но не заменять HTML-структуру. Headings, copy, work history, skills и calls to action должны оставаться доступны в документе и в failure state.

### Responsive serial recomposition

Сложные wide scenes можно преобразовать в линейный mobile tour, сохранив порядок и обрезав только decorative layers. Проверка обязана включать 768, 390 и 320 px, document overflow и keyboard order.

## 15. Не копировать

Нельзя переносить имя Diego Sevilla, логотип, тексты, portrait, профессиональные изображения, иллюстрации, circuit compositions, видео, WebGL-сцены, employer/technology/award marks и route copy как готовые assets. Нельзя выдавать перечисленные awards или опыт за независимые подтвержденные факты.

Не следует копировать и дефекты: autoplay без контроля, random-character semantic states, отсутствие reduced-motion, incomplete project route, unverifiable award list, нестабильное cookie rejection state, focusable background, безымянный modal close contract и first-party form без policy.

Допустимо абстрагировать светлую technical palette, semantic parallel route, staged biography и responsive serial recomposition.

## 16. Уроки для будущего плагина DesignPro+

1. `environmental-skill-demonstration` должен оценивать совпадение medium и capability, но не подменять им delivery outcomes.
2. `scroll-staged-editorial-reveal` нельзя подтверждать без статической readability и reduced-motion capture.
3. Reduced-motion gate обязан проверять не только CSS media query, но фактическое время video, typewriter timers, split text и скрытые transforms.
4. `split-text-animation-needs-intact-semantics` должен сравнивать visible DOM с accessibility snapshot после settle и в reduced-motion state.
5. `complex-motion-requires-fallback` должен включать context-loss/failed-canvas сценарий, если experience зависит от WebGL.
6. Project integrity важнее количества визуальных модулей: unfinished single record с inert CTA блокирует portfolio/case taxonomy.
7. Award claims нельзя нормализовать как authority proof без body, category, year, work и source URL.
8. Формальное наличие `alt` недостаточно: proof-bearing media нужно связывать с project, role, ownership/credit и destination.
9. Mobile menu считается компактным только вместе с `aria-expanded`, focus placement, background isolation и закрытым inert state.
10. Modal video требует named close action, предсказуемого focus и keyboard exit даже при использовании privacy-enhanced iframe.
11. First-party lead form обязан иметь обнаруживаемую first-party privacy/legal policy до сбора данных.
12. Не создавать новую taxonomy visual language по одному яркому сайту; сохранить специфику в descriptor `illustrated-circuit-scroll-staged-creative-developer-portfolio`.
13. Возможное правило о promotion placeholder depth пока не добавлять: project-side failure уже покрывают существующие route/content-integrity rules.

## 17. Источники и ограничения

Источники: публичные страницы `https://diegosevilla.dev/`, `/projects`, `/awards`, `/my-blog`, `/interests`, `/contact`; accessibility snapshots; DOM/style audits; route/link inventories; screenshots; browser logs; autoplay/reduced-motion measurements; mobile navigation и video-modal states. Надежные captures и JSON evidence перечислены в `EVIDENCE_BRIEF.md`.

Ограничения:

- contact form не отправлялась, персональные данные не вводились;
- cookie acceptance не выполнялась; использовался rejection choice `Cookie diet`;
- third-party social/profile/Wattpad destinations не исследовались глубоко;
- awards, employment, years of experience и авторство client media не подтверждались независимыми источниками;
- random-character states документируют наблюдаемое поведение, но причина в исходном коде не диагностировалась;
- полный keyboard Tab traversal закрытого menu не выполнялся, поэтому вывод ограничен DOM/state semantics и accessibility snapshot;
- exact orange token, global container, spacing scale и mobile typography metrics надежно не изолированы и оставлены неизвестными;
- DOM bundles, proprietary fonts, private data и защищенные материалы не загружались;
- выводы относятся к live-состоянию 2026-07-25;
- в будущие продукты можно переносить только абстрактные принципы, а не идентичность или материалы сайта.
