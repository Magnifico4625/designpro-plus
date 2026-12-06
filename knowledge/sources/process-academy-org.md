# Process Academy — compact evidence note

- Source ID: `process-academy-org`
- URL: https://process-academy.org/en/
- Captured: 2026-07-17
- Reviewed: 2026-07-17
- Full report SHA-256: `2aa26092f95dcad772bdec2a9b6e57e03107574a90ab4d39ffdf3f84ae9365c4`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Process Academy заслуживает включения в библиотеку как сильный пример **time-budgeted educational storytelling**. Вместо обычного каталога курсов сайт начинает с простого выбора глубины: Brainsnack занимает до 30 секунд, Microlearning — 1–3 минуты, Gigalearning — от 30 минут до часа. Эти интервалы становятся не мелкой подписью, а архитектурой страницы, цветовым кодом и сценарием движения.

Вторая сильная идея — космическая learning-система. Астронавт путешествует через hero, контентные форматы, темы, приложение и community. За счёт повторения mascot и orbit-графики страницы ощущаются частями одного продукта.

Однако дизайнерская сила заметно опережает эксплуатационную зрелость. В июле 2026 года сайт продолжает держать promotion старта `23.01.2025`; Trainings и Community сообщают, что предстоящих активностей нет; множество карточек ведёт на `#coming-soon`. Reduced-motion не прекращает вращения и floating motion, закрытое mobile-меню остаётся доступным для assistive technology, а клонированная topic-carousel многократно повторяет одни и те же ссылки.

Итог: сильный референс для индивидуальной образовательной метафоры, content-format architecture и product visualization; слабый референс для freshness governance, accessibility и доказательства результатов обучения.

## 10. Сильные решения

1. **Duration as architecture.** Пользователь понимает цену внимания до выбора материала.
2. **One metaphor across the ecosystem.** Mascot, orbit lines, badges и particles соединяют маркетинг, curriculum и app.
3. **Product proof after brand desire.** Learn App показывает настоящий interface, Spider Map и Skill Tree.
4. **Category-native signals.** BPMN, CMMN, DMN, RPA, Process Mining и curriculum bundles делают академию предметной.
5. **Responsive mode switch.** Mobile сохраняет narrative meaning без fragile pinning.
6. **Single-family typography.** Onest доказывает, что role clarity не требует font soup.
7. **Retrieval practice as interaction.** Quiz превращает pedagogical claim в небольшой действующий sample.

## 11. Слабые решения и риски

### UX и content operations

- глобально смонтирован устаревший cohort promotion;
- `No upcoming trainings` и `No upcoming events`;
- 12 hash/placeholder routes на homepage;
- непоследовательные offering URLs;
- learning обещания без доступного destination.

### Accessibility

- отсутствует реальная reduced-motion policy;
- hidden headings зависят от scroll state;
- closed mobile overlay не inert;
- Escape не закрывает menu;
- carousel clones повторяют interactive links;
- topic filters не объявляют selected state;
- carousel сообщает `4 of 3`, `5 of 3`, `6 of 3`;
- private-use icon glyphs попадают в accessible names.

### Evidence

- нет измеримых learning outcomes;
- Harvard quote не имеет source context;
- community не показывает текущую cadence;
- app screens показывают модель, но не доказанный пользовательский результат.

### Performance и maintainability

- 209 image nodes на homepage;
- вертикальные WebP высотой более 9k px;
- dynamic page height при lazy-load/pinning;
- семь font files, несмотря на одну family;
- сложный custom WordPress theme runtime требует специализированной поддержки.

## 14. Reusable patterns

### Time-budgeted learning ladder

Показывать формат через реальную цену внимания: quick fact, short module, deep dive, retrieval check. Каждый уровень должен менять не только label, но и density, activity и expected outcome.

### Competency map as progress proof

Связать overview уровня знаний и dependency path: radar/spider view отвечает «где я», skill tree — «что нужно изучить дальше».

### Mascot-guided exploration system

Использовать owned character как повторяющегося проводника через value proposition, product explanation, community и conversion. Mascot не заменяет curriculum, dates или outcomes.

### Taxonomy as contents page

Давать техническим аббревиатурам readable full names и conceptual filters. Selected state, result relationship и empty states должны быть семантическими.

## 15. Не копировать

- логотип Process Academy;
- astronaut character, rocket, planet и конкретные poses;
- фирменную комбинацию orbit geometry и speech bubbles;
- тексты Brainsnack/Microlearning/Gigalearning как брендовые названия без проверки прав;
- screenshots Learn App;
- course icons, badges и illustrations;
- точную цветовую последовательность сцен;
- content, quotes и curriculum wording.

В плагин переносится принцип visible time budget, competency mapping, mascot governance и responsive mode switch, а не конкретная космическая айдентика.

## 16. Уроки для будущего плагина DesignPro+

1. **Начинать образовательное направление с inventory learning formats.** Для каждого нужны duration, depth, interaction, outcome и available content.
2. **Не предлагать cinematic learning story без static contract.** Все headings, modules и routes должны существовать при reduced motion.
3. **Проверять operational freshness как часть дизайна.** Cohort, event и training cards нуждаются в start/end/expiry, owner и empty state.
4. **Отделять brand world от proof.** Mascot создает желание, curriculum и product UI дают доказательство.
5. **Одна font family может быть более coherent, чем несколько expressive roles.**
6. **Learning map считается proof только при понятной модели оценки и реальных learner states.**
7. **Каждый format promise должен вести к опубликованному content destination.** `Coming soon` не может занимать роль главного доказательства.
8. **Filter controls требуют selected semantics и связи с results.**
9. **Carousel clones должны быть inert.**
10. **Community нельзя засчитывать как authority без current cadence.**
11. **Длинная mobile-экспедиция требует progress, chapter index или skip.**
12. **Все institutional quotes и labels требуют publication-level source context.**

## 17. Источники и ограничения

Проверены:

- https://process-academy.org/en/
- https://process-academy.org/en/why-the-process-academy/
- https://process-academy.org/en/topics/
- https://process-academy.org/en/learn-app/
- https://process-academy.org/en/community/
- https://process-academy.org/en/trainings/
- https://process-academy.org/en/trainings/bpm-ai-offering/

Инструменты: live browser inspection, DOM/accessibility snapshots, computed styles, responsive viewports, CDP reduced-motion emulation, repeated-frame comparison и page-asset inventory.

Ограничения:

- формы не отправлялись;
- внешний Spotify podcast не исследовался;
- authentication и закрытая Learn App не проверялись;
- learning outcome claims не подтверждались внешними исследованиями;
- точный source Harvard quote не установлен;
- page height менялся при lazy initialization, поэтому зафиксированные значения относятся к наблюдаемым состояниям;
- screenshot evidence отражает состояние сайта 2026-07-17 и не является разрешением на повторное использование assets.
