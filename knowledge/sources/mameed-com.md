# Mameed — compact evidence note

- Source ID: `mameed-com`
- URL: https://mameed.com/
- Captured: 2026-07-17
- Reviewed: 2026-07-17
- Full report SHA-256: `2ef7239496c20e02e6fd598e27f591e56d3b46a870189f50423211b60767428d`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения как **сильная, но проблемная референсная работа**. Его лучшая идея — не отдельный эффект, а система: дерево, бетонное основание, холодное небо и крупная редакционная типографика превращают профессиональный рост в сквозную метафору. Один визуальный объект связывает hero, три вводных главы, биографию и общий тон портфолио.

Одновременно live-версия демонстрирует критическую цену сложного scroll-runtime. На desktop после первого блока высотой 4500 px секции About, Experience, Projects, Reviews и Contact стабильно оставались с вычисленным `opacity: 0`. Это воспроизведено после загрузки, reload, прямого скролла, native wheel и при `prefers-reduced-motion: reduce`. На mobile контент видим, но фиксированный логотип постоянно перекрывает активные заголовки и текст.

Для DesignPro+ сайт ценен не как готовый рецепт реализации, а как доказательство двух противоположных правил: **семантическая метафора может сделать личное портфолио уникальным; motion никогда не должен владеть доступностью основного контента**.

## 10. Сильные решения

1. **Метафора как система.** Дерево управляет объектом, copy, последовательностью, цветом и общей темой роста.
2. **Три intro-главы в одном пространстве.** Личность, работа и социальность не выглядят тремя шаблонными benefit-card.
3. **Биографическая причинность.** Игры, учеба, преподавание, агентство, крупная компания и магистратура связаны в понятную профессиональную траекторию.
4. **Разделение type roles.** Выразительный serif не захватывает интерфейс; Montserrat сохраняет операционную ясность.
5. **Широкая proof-лестница.** Стек, работодатели, проекты, Highlights, коллеги и direct contacts создают много точек доверия.
6. **Неравная проектная мозаика.** Разные assets получают разный визуальный вес, а mobile сохраняет эту иерархию.
7. **Личный голос.** Тексты про кнопки, игры, интернет и отсутствие стандартного footer делают автора запоминаемым.

## 11. Слабые решения и риски

- **Критический desktop regression:** большая часть страницы невидима.
- **Нет reduced-motion static contract:** preference распознается, но контент не раскрывается.
- **Persistent mobile overlap:** логотип закрывает содержимое на многих главах.
- **Нет mobile wayfinding:** 17,5k px приходится проходить линейно.
- **Слабая семантика:** нет H1; clickable nav labels — H3.
- **Case-study depth отсутствует:** проекты ведут сразу на внешние сайты.
- **Неподтвержденные claims:** «millions of daily users», эффективность и признание требуют контекста, источника и точной роли.
- **Testimonials не раскрывают доказательство:** в извлеченном тексте есть имена/должности, но нет конкретных цитат.
- **Сломанные contact routes:** WhatsApp и LinkedIn в body ведут на ошибочные относительные URL.
- **Alt integrity:** разные изображения получают один нерелевантный alt.
- **Low-contrast states:** бледный текст близок к исчезновению.
- **Высокая regression surface:** scroll, responsive opacity, fixed layers, video и длинная страница требуют системного e2e/visual QA.

## 14. Reusable patterns

### Semantic metaphor system

Один смысловой объект управляет минимум тремя слоями — copy, media, palette, motion или transitions — и объясняет реальный путь/механизм. Mameed добавляет четвертый независимый источник к уже валидированному pattern.

### Biographical trust ladder

Порядок `identity → origin → learning → employers → projects → peers → contact` подходит для найма и экспертных услуг, когда каждый слой содержит проверяемые факты.

### Dual-channel typography

Редакционный display-font для личности и narrative; нейтральный sans-serif для body, controls и data.

### Unequal media mosaic

Размер изображения следует важности и качеству evidence. Mameed становится третьим независимым источником, переводя pattern в validated/high.

### Shared-object chapter continuity

Один owned asset продолжается через несколько последовательных глав и визуально доказывает, что это одна история, а не набор секций. Применять только с независимым статическим reading order.

## 15. Не копировать

- конкретное дерево, бетонное основание, hero-композицию и фотографии;
- имя, логотип и авторский copy;
- CV, контакты, биографию и проектные claims;
- project screenshots и client assets;
- точную трехкадровую постановку `01/02/03`;
- SK Zweig без проверки лицензии;
- scroll-код, который скрывает целые primary sections;
- fixed mobile logo без safe-area;
- чужие testimonial identities.

## 16. Уроки для будущего плагина DesignPro+

1. **Сначала механизм метафоры.** Плагин должен спросить: что в продукте или биографии реально растет, соединяется или трансформируется? Без ответа запрещать декоративную theme.
2. **Один asset может заменить десятки generic sections.** Но DesignPro+ должен требовать ownership, responsive crops и смысловую карту его состояний.
3. **Для personal portfolio нужен proof architecture.** Биография без проектов сентиментальна; проекты без роли поверхностны; логотипы и имена без контекста не являются proof.
4. **Статическое состояние — источник истины.** Основной контент по умолчанию видим; reveal может только улучшать дочерние элементы.
5. **Нельзя скрывать section/root opacity.** Plugin audit должен находить `opacity: 0`, `visibility: hidden` и transforms на крупных content containers без verified activation/fallback.
6. **Reduced motion обязан раскрывать, а не только останавливать.** Проверка должна выполняться до load и сравнивать полноту normal/static content.
7. **Persistent identity требует safe area.** Любой fixed logo/nav проверяется на пересечение каждого heading и action во всех breakpoint.
8. **Длинный mobile story требует chapter access.** 17,5k px без section routes — блокирующий UX-риск.
9. **Contact integrity — часть conversion QA.** Внешние routes должны проходить автоматическую проверку схемы, origin и destination.
10. **Originality и coherence оцениваются отдельно.** Сильный hero не компенсирует невидимый desktop-контент, broken links или слабую семантику.

## 17. Источники и ограничения

### Источники

- Live homepage `https://mameed.com/`, 2026-07-17.
- DOM snapshot, computed styles, heading/link/media inventory.
- Desktop 1440×900 и mobile 390×844.
- Normal и `prefers-reduced-motion: reduce`.
- Named screenshots в `evidence/screenshots/`.
- Raw evidence и rule coverage в `.cloner-worktrees/mameed-com/docs/research/mameed.com/`.

### Ограничения

- Сайт может измениться после даты захвата.
- Desktop hidden-state описывает воспроизводимое состояние текущей live-версии в исследовательском браузере; оно не доказывает одинаковый сбой во всех браузерах и устройствах.
- Технологический профиль Vue/smooth-scroll является inferred по compiled assets и runtime classes; package manifest не публиковался.
- Уникальные изображения и font-файлы не переносились в библиотеку.
- Внешние проекты не разбирались как самостоятельные сайты.
- Численные claims не верифицировались вне страницы и поэтому не считаются подтвержденными outcomes.
