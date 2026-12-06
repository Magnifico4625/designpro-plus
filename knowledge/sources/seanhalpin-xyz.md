# Seán Halpin — compact evidence note

- Source ID: `seanhalpin-xyz`
- URL: https://www.seanhalpin.xyz/
- Captured: 2026-07-24
- Reviewed: 2026-07-24
- Full report SHA-256: `12ae97e18abffc930a157c4668cee4bfab25615782c93559eccc6636ae95afd3`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения в библиотеку как сильный пример персонального портфолио, где визуальная индивидуальность не заменяет доказательства, а организует путь к ним. Неравная desktop-мозаика сразу задает приоритет проектов, mobile сохраняет тот же смысловой порядок, а routed cases, About, Play и Notes показывают разные грани практики: delivery, опыт, собственные инструменты и мышление.

Главное ограничение — глубина доказательств неодинакова. Репрезентативный AI-кейс хорошо показывает контекст, роль, команду, процесс и прототипы, но не публикует измеримый outcome, метод тестирования, attributable feedback или четкую границу между экспериментом и shipped result. Кроме того, runtime canvas, autoplay video и закрытый chat нарушают часть заявленного accessibility-намерения. Поэтому сайт полезен как пример authored portfolio architecture, но не как эталон outcome-backed case study или reduced-motion реализации.

## 10. Сильные решения

1. **Размер project module выражает реальный приоритет.** Мозаика не маскирует разные веса работ одинаковыми cards.
2. **Mobile сохраняет смысловую последовательность.** Responsive serialization не меняет narrative ради визуальной симметрии.
3. **Project routing в основном целостен, но record integrity нарушена.** Все шесть label/path/H1 комбинаций совпали, однако stale document title Droplette относится к другому проектному контексту и блокирует полное подтверждение единой project record.
4. **Identity и proof разведены по слоям.** Animated canvas создает узнаваемость, а media внутри cards и cases несет содержание.
5. **Несколько типов авторского proof дополняют друг друга.** Cases, biography, tools и notes показывают delivery, опыт, инициативность и мышление.
6. **Representative case называет роль и collaborators.** Это сильнее анонимной галереи mockups.
7. **Изображения в основном имеют осмысленное semantic treatment.** About photography описана, декоративные previews внутри уже названных Play links не дублируют accessible name.
8. **Static readability сохраняется при reduced motion.** Это положительное наблюдение, но фактический scroll-staged reveal на проверенных маршрутах не был зафиксирован.

## 11. Слабые решения и риски

1. **AI case не завершает evidence stack.** Нет quantified outcomes, testing method, attributable feedback и ясной shipped boundary.
2. **Reduced motion не управляет canvas.** Runtime background продолжает меняться.
3. **Reduced motion не останавливает весь autoplay.** `confetti.mp4` остается playing.
4. **Closed chat не inert.** Close, intents, Message и input остаются mounted и focusable с `tabIndex=0`.
5. **Chat semantics неполны.** Нет dialog role, accessible name для close button и label/name/placeholder для input; snapshot показывает unnamed buttons.
6. **Narrow navigation достигает края viewport.** На 320 px Work item частично выходит за левую границу.
7. **Contact/privacy governance не подтвержден.** Input есть, first-party policy route не найден, но submission и processor не проверялись; это uncertainty, а не доказанный privacy defect.
8. **Droplette document title выглядит устаревшим.**
9. **Autoplay videos не имеют видимых controls.**
10. **Runtime complexity выше необходимого для статического портфолио.** Canvas, route transitions, multiple video loops и custom chatbot требуют отдельного accessibility и maintenance бюджета.
11. **Console error carbon badge зафиксирован**, но видимого user-facing outage не наблюдалось.

## 14. Reusable patterns

### Unequal media mosaic

Давать проектам разные размеры только при реальной разнице в приоритете или explanatory weight. Mobile должен сериализовать их в заранее названный semantic order без горизонтального canvas.

### Case-study evidence stack с явной границей

Контекст, роль, команда, процесс и artifacts уже образуют полезный case. Но validation, outcomes и attributable feedback должны быть отдельными обязательными слоями либо явно помечаться как отсутствующие.

### Portfolio promo grid для авторских продуктов

Secondary tools и experiments можно показывать как отдельные campaign-like modules, если link name уже объясняет назначение, а decorative preview не создает дублирующую семантику.

### Motion-independent content order

Headings, navigation, project order и case content остаются читаемыми при reduced motion. Это не подтверждает отдельный scroll-reveal pattern: на проверенных маршрутах наблюдались route/card/canvas motion, но не фактический scroll-staged reveal.

## 15. Не копировать

- имя, биографию, карьерную историю и тексты Seán Halpin;
- portraits, travel photography, project screenshots, Help Scout captures, avatars, Figma/plugin artwork и videos;
- exact canvas palette, pastel sequence, sparkle motifs и card arrangement;
- custom chat persona;
- proprietary fonts;
- названия, artwork и content собственных инструментов;
- точную route-transition choreography.

Переносимы только абстрактные принципы: выраженный приоритет проектов, responsive semantic serialization, authored experiments как proof и routed case depth.

## 16. Уроки для будущего плагина DesignPro+

1. **Сначала ранжировать проекты, затем выбирать grid.** Unequal mosaic допустима только при зафиксированной content priority.
2. **Mobile order является частью design decision.** Плагин должен требовать named reading order до генерации desktop asymmetry.
3. **Ambient identity не считается proof.** Canvas и декоративная motion-система не заменяют artifacts, context и outcomes.
4. **Case completeness проверяется по слоям.** Context, role, process, artifacts, validation, outcomes и attribution отмечаются независимо; красивый prototype не получает статус outcome-backed автоматически.
5. **Authored tools расширяют capability proof.** Но их следует отличать от shipped client outcomes.
6. **Reduced-motion audit должен наблюдать runtime во времени.** CSS media-query scan недостаточен для canvas и video.
7. **Каждый autoplay asset входит в motion register.** Для него нужны pause/control, poster/static alternative и verified reduced-motion state.
8. **Closed overlay должен проходить focus audit после визуального закрытия.** Off-screen displacement не эквивалентен `inert`, removal или корректному `aria-hidden`.
9. **Project entity включает document metadata.** Совпадающих href и H1 недостаточно, если title/canonical относятся к другому проекту.
10. **First-party input требует governance check.** Отсутствие найденной policy нельзя автоматически назвать нарушением без проверки submission flow, но это блокирует положительный trust verdict.
11. **Accessibility principle не равен conformance claim.** Личная ценность может быть описана честно, но behavioral defects все равно учитываются в implementation audit.
12. **Originality и accessibility оцениваются отдельно.** Сильная авторская система не компенсирует focusable closed chat или продолжающийся runtime motion.

## 17. Источники и ограничения

Источники:

- https://www.seanhalpin.xyz/
- https://www.seanhalpin.xyz/about
- https://www.seanhalpin.xyz/fun
- https://www.seanhalpin.xyz/notes
- https://www.seanhalpin.xyz/work/ai
- route-integrity checks для `/work/docs`, `/work/plugins`, `/work/mobile`, `/work/doodler`, `/work/droplette`;
- named desktop/mobile screenshots, DOM geometry, accessibility snapshots, computed styles, media/runtime inventory и reduced-motion frame comparison от 2026-07-24.

Ограничения:

- authentication, form submission, downloads и asset-bundle collection не выполнялись;
- `/robots.txt` не удалось прочитать через browser client; публичная страница сообщала `robots: index,follow`;
- tablet screenshot отвергнут, поэтому tablet вывод основан на DOM geometry;
- transition-state mobile screenshot отвергнут как несформировавшийся кадр;
- page height менялась после lazy-media settlement;
- ownership/license records для media публично не проверены;
- contact message не отправлялось, processor/storage/controller не установлены;
- footer visual control не взаимодействовался, его семантика неизвестна;
- outcome claims и employment history не проверялись независимыми внешними источниками;
- сайт может измениться после даты захвата.
