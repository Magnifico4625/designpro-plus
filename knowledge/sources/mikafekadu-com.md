# MikaEl Fekadu — compact evidence note

- Source ID: `mikafekadu-com`
- URL: https://www.mikafekadu.com/
- Captured: 2026-07-25
- Reviewed: 2026-07-26
- Full report SHA-256: `2aba21e0544855ad21b5c072c55e027aa505e24b8798957e397acadc0dda26ab`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения в библиотеку как выразительный пример связки «типографический project index → routed visual cases». Одиннадцать проектов можно быстро распознать по крупным названиям, нумерации и сервисным descriptors; каждый record открывает согласованную страницу с project heading, context, challenge, approach и серией identity artifacts. Темный редакционный холст, оранжевые сигналы, английские и амхарские labels создают узнаваемую персональную систему без необходимости превращать homepage в обычную карточную сетку.

Главное ограничение — визуальная глубина не превращается в надежное доказательство результата. Representative cases не содержат quantified outcomes, testing, attributable feedback или validation method, а подавляющее большинство proof-bearing images имеет пустой `alt`. Autoplay продолжает работу при reduced motion и не имеет паузы; slider bullets, menu overlay и contact form содержат серьезные keyboard/semantics failures. Поэтому сайт полезен одновременно как положительный референс композиции и как контрпример того, как сильный визуальный portfolio layer может потерять accessibility, trust и conversion integrity.

## 10. Сильные решения

1. **Типографический project index.** Номер, descriptor, крупное имя и route образуют быстрый record, который помогает оценить breadth до чтения cases.
2. **Надежная route binding.** Все 11 records согласованы с destination URL, canonical, title и headings.
3. **Переход от capability к case depth.** Homepage сначала формулирует четыре service roles, затем открывает project-specific context, approach и deliverables.
4. **Общий shell для разнородных проектов.** Темный editorial canvas и оранжевые сигналы удерживают разные brand identities в одной авторской системе.
5. **Неравная media hierarchy.** Разные масштабы logo, color, typography и stationery artifacts создают содержательный ритм вместо одинаковых карточек.
6. **Сохранение semantic sequence на mobile.** Representative case не переставляет главные главы и не выводит media за document viewport.
7. **Bilingual identity layer.** English/Amharic labels усиливают персональный и региональный контекст без подмены project content.

## 11. Слабые решения и риски

- Cases демонстрируют process/artifacts, но не дают quantified outcomes, testing, validation или attributable client feedback.
- Plantable Bags имеет 17 empty-alt images из 19, Dess Music — 26 из 28; похожее распределение наблюдалось на остальных visited cases.
- Slider autoplay не имеет паузы и продолжает работу при reduced motion.
- Pagination не соответствует native button keyboard model: Enter работает, Space — нет.
- Split/replacing headings показывают неполные строки.
- Menu activator несемантичен; overlay не управляет focus/background, не закрывается Escape и переполняется внутри viewport.
- Long mobile story не имеет локальной навигации.
- Contact form action разрешается в `/contact/undefined`; About copy — в `/about/undefined`.
- Visible form controls не имеют IDs, associated labels, `aria-label` или placeholder, имеют `tabindex="-1"` и отображаются как unnamed textboxes.
- Submit реализован вложенными `div` без role и keyboard tabindex.
- Form использует GET для имени, email, телефона, website и message.
- First-party privacy, terms или legal route на Contact/About не обнаружен.
- Homepage image alts формально заполнены, но содержат quality issues, например `Deesign Showcase`.
- Заявление `10+ years`, биография и client authority остаются непроверенными first-party claims.
- GSAP warning, route runtime error, duplicate Meta Pixel и Instagram asset errors повышают стоимость поддержки.

## 14. Reusable patterns

### Типографический index перед case depth

Крупное project name, короткий service descriptor, номер и один route позволяют быстро оценить диапазон работ. Требуются однозначная запись проекта, корректный destination, доступный control model, pause/reduced-motion и эквивалентный mobile order.

### Capability-to-case bridge

Небольшой набор service roles объясняет, что делает автор, а project index показывает, где это доказано. Каждый case должен явно связать role, scope, deliverables и result, а не полагаться на визуальную привлекательность.

### Unequal artifact sequence

Logo, palette, type, stationery и merchandise получают разные масштабы в зависимости от роли в проекте. На mobile порядок должен сохранять объяснение, а не превращать artifacts в случайную фотоленту.

### Bilingual utility layer

Второй язык может сопровождать global routes и labels, усиливая авторскую локальность. Он должен оставаться читаемым, семантически эквивалентным и не использоваться как декоративная замена понятному action label.

### Dark shell as portfolio stabilizer

Единый темный canvas, белый content layer и один signal accent могут удерживать разноцветные project identities без создания отдельной UI-темы для каждого case. Контраст, proof metadata и copyright boundary остаются обязательными.

## 15. Не копировать

Нельзя переносить имя, логотип, тексты, biography, Amharic/English формулировки, client marks, case imagery, brand identities, project assets, custom fonts или точную dark-orange айдентику MikaEl Fekadu. Авторство, commissioning и лицензии media/fonts публично не подтверждались.

Не следует копировать и дефекты: uncontrolled autoplay, non-native slider bullets, incomplete split text, empty-alt proof imagery, non-semantic menu, overlay без focus isolation, excessive internal width, undefined form endpoint, unnamed controls, GET submission и отсутствие first-party policy.

## 16. Уроки для будущего плагина DesignPro+

1. `typographic-project-index` полезен только при строгой route-to-record сверке; здесь все 11 destinations дают положительное evidence.
2. Один проектный case не становится `outcome-backed-case-study`, если есть challenge, approach и красивые artifacts, но нет validation, outcome и attributable feedback.
3. DesignPro+ должен проверять semantic metadata не только на homepage grid, но и внутри routed proof depth: формально хорошая главная не компенсирует empty-alt cases.
4. Slider control должен быть native `button` или полностью реализовывать Enter, Space, name и active-state semantics.
5. Reduced-motion обязан отключать timed project progression, а не только смягчать transitions.
6. Autoplay index требует доступного pause/stop и статически читаемого первого/выбранного state.
7. Split-text audit должен ловить неполные строки в visible DOM и accessibility representation.
8. Full-screen navigation не считается готовой без keyboard activator, `aria-expanded`, focus transfer/containment, Escape, restoration и background inertness.
9. Long mobile portfolio требует локального index, skip routes или другого wayfinding, даже если document не переполняется по горизонтали.
10. Contact coherence audit должен проверять реальный form action, method, control names, focusability, submit semantics и policy route.
11. Bilingual labels — вариант существующего identity layer, а не основание создавать новый visual-language или metaphor pattern по одному сайту.
12. Связка dark-editorial + kinetic index + routed artifacts может быть reusable направлением, но должна синтезироваться с чужими доказательными и accessibility решениями, а не копироваться как готовая тема.

## 17. Источники и ограничения

Источники: публичные страницы `https://www.mikafekadu.com/`, `/about/`, `/contact/` и 11 routes:

- `/work/plantable-bags/`;
- `/work/dess-music/`;
- `/work/cosmos-mto/`;
- `/work/kalandras-podcast/`;
- `/work/haben-fabrics/`;
- `/work/arts_by_aklil_logo_design/`;
- `/work/yaconbuilding-contractor/`;
- `/work/roa-trading/`;
- `/work/gouder-wines/`;
- `/work/ashara-architecture/`;
- `/work/mastewal-eyayu/`.

Проверялись screenshot states, computed styles, document dimensions, routes/canonical/headings, image alternatives, keyboard behavior slider, normal/reduced-motion progression, menu open/closed/Escape states, accessibility snapshot, contact form semantics и browser logs. Надежные visual evidence и исключенные поврежденные captures перечислены в `EVIDENCE_BRIEF.md`.

Ограничения:

- form submission, сообщение, звонок, email, social login и ввод персональных данных не выполнялись;
- external social profiles не проходили независимую account/authenticity проверку;
- client claims, `10+ years`, образование, employment, authorship, commissioning, media rights и font licensing не подтверждались;
- полный no-JS test и надежность static fallback не проверялись;
- каждый artifact внутри всех 11 cases не сверялся вручную с отдельным project record;
- outcome, testing, client validation и commercial impact не обнаружены и не выводились из visual quality;
- damaged, mislabelled и superseded screenshots, перечисленные в brief, не должны переноситься в постоянную библиотеку;
- выводы относятся к live-состоянию 2026-07-25–2026-07-26;
- в будущий DesignPro+ допустимо переносить только абстрактные композиционные и decision principles.
