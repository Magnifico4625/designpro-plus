# Reiko Wakai — compact evidence note

- Source ID: `reikowakai-com`
- URL: https://www.reikowakai.com/
- Captured: 2026-07-22
- Reviewed: 2026-07-22
- Full report SHA-256: `1ed2857b89f15a4470f28ffd684452920f8a5a6a0a3e8e9092c11ff151b4735b`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

**Наблюдение.** Нейтральная белая оболочка почти исчезает, оставляя фотографиям роль носителя цвета, сюжета и темпа. Первый 980 px mosaic выстраивает портретные и пейзажные кадры в контролируемые пары, а не в случайную masonry-ленту.

**Вывод.** Сайт заслуживает включения в библиотеку за доказанный desktop-принцип: спокойный shell усиливает сильный портфолио-архив. Он не является образцом готового production-решения: на 390 px недоступны ключевые навигационные и контактные действия.

## 10. Сильные решения

**Наблюдение.**

- Неравные portrait/landscape модули создают иерархию без одинаковых cards.
- White shell создаёт контрастный контейнер для разных campaign worlds.
- Цветовой переход pink -> yellow/black -> red/gold -> violet связывает первый chapter, не заменяя фотографии UI-эффектами.
- Ясные work categories и Contact связывают авторские артефакты с коммерческой discoverability.

**Вывод.** Переносимыми являются restraint shell, content-prioritized mosaic и art-directed sequence, но лишь при наличии подходящих изображений, подтверждённых прав и заранее определённого mobile order.

## 11. Слабые решения и риски

**Наблюдение.** 39/39 Home images, 6/6 Fashion, 41/41 Beauty, 16/16 Commercial и 8/8 Video thumbnails имеют empty alt; на Editorials 6/8 empty, остальные два - filenames. Video route не имеет наблюдаемого H2. Contact form собирает required name/email и optional subject/message, но рядом не найдены first-party privacy/terms link, controller/purpose/retention disclosure или consent checkbox. Only Wix competition and zero-gravity event verified in official Wix record; остальная биография, клиенты и публикации не проверялись. Capture тяжёлых secondary routes тайм-аутился.

**Вывод.** Риски accessibility, privacy governance и mobile conversion высоки. Тайм-аут захвата - ограничение исследования, а не доказательство runtime failure. Внешне подтверждённый конкурс не подтверждает все карьерные и клиентские claims.

## 14. Reusable patterns

**Вывод.**

- **Desktop mosaic sub-mechanism:** неравный размер медиа отражает приоритет и aspect-ratio; Reiko Wakai остаётся counterexample полного `unequal-media-mosaic`, потому что mobile reading order не сохраняется.
- **Chromatic adjacency observation:** соседние кадры связаны colour temperature, направлением силуэта и prop geometry. Это site observation внутри существующего знания о gallery rhythm, не новый pattern ID.
- **Quiet gallery shell:** нейтральная UI-оболочка оставляет портфолио главным выразительным и proof-слоем. Это style descriptor, а не самостоятельная структурированная запись.

Все переносимые варианты требуют архива с проверенными правами/licensing, semantic metadata, project context и mobile QA. Имена кампаний, изображения и конкретный порядок Reiko Wakai не являются reusable.

## 15. Не копировать

**Вывод.** Не переносить фотографии, лица, styling, props, colour sequences, crop decisions, logo/name, biography, client/publication lists, competition wording, navigation labels, video files, filename labels и конкретную композицию mosaic. Новая работа должна использовать собственный content model и независимую art direction.

## 16. Уроки для будущего плагина DesignPro+

**Вывод.**

1. До выбора media-first direction инвентаризировать category-native proof assets, права, контекст и mobile crops.
2. Использовать `unequal-media-mosaic` только с priority map и именованным mobile reading order; min-width canvas не является fallback.
3. Для кампаний с множеством сильных кадров оценивать relationship metadata (цвет, silhouette direction, prop geometry) отдельно от card size; это даёт осмысленную sequence, а не случайную masonry.
4. Coherence audit обязан проверять alt/caption/project record, названия media controls, privacy route формы, claim provenance, focus/keyboard и reduced-motion static contract.
5. Не считать наличие CSS `prefers-reduced-motion` доказательством поведения без эмуляции preference и проверки всех video states.

## 17. Источники и ограничения

**Наблюдение.** Источник - `EVIDENCE_BRIEF.md`, desktop screenshot `evidence/desktop-home-top.png`, mobile screenshot `evidence/mobile-home.png`, DOM/semantic/accessibility observations и official Wix press-room record, собранные 2026-07-22. Full-page stitched screenshots повторяли initial viewport и исключены как недостоверные. Form не отправлялась; hover, keyboard focus order, performance, rights records, actual autoplay state и reduced-motion behavior не тестировались.

**Вывод.** Выводы ограничены указанным evidence. Наблюдения о policy, authority и motion нельзя расширять до утверждений о полном compliance или runtime-поведении.
