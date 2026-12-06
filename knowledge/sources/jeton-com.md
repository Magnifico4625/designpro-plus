# Jeton — compact evidence note

- Source ID: `jeton-com`
- URL: https://www.jeton.com/
- Captured: 2026-07-16
- Reviewed: 2026-07-16
- Full report SHA-256: `fbb5dc1d0bb4b9c7996995746560c9b70bdf5503121832de3e6395992564349b`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Jeton заслуживает включения в библиотеку. Его сила не только в эффектной коралловой 3D-графике, а в том, что сложный кошелек сведен к запоминаемой системе действий **Add → Send → Exchange**, а затем подкреплен интерактивной репетицией транзакции. Сайт доказывает, что consumer-fintech не обязан выглядеть как очередной синий банковский лендинг.

Главный предел направления — высокая зависимость от дорогих брендовых ассетов и motion. Кроме того, эмоциональная убедительность заметно сильнее доказательной: масштабные заявления и testimonials не имеют достаточно полного видимого источника.

## 10. Сильные решения

- **Action-verb spine.** Три глагола связывают копирайтинг, цвет, иконки, motion и реальные product states.
- **Interactive transaction rehearsal.** Пользователь может выбрать конкретный шаг, увидеть интерфейс и перезапустить последовательность.
- **Proprietary material continuity.** Один абстрактный материал соединяет эмоциональный hero и функциональные сцены.
- **Campaign-module coherence.** Зеленые, синие, розовые и коралловые главы различаются, но общие type, geometry и dock не дают им распасться.
- **Desktop/mobile semantic parity.** Mobile сохраняет не картинку desktop, а ключевые отношения между действиями и продуктом.
- **Closed-overlay hygiene.** Скрытые menu/drawer остались mounted, но наблюдались с `inert`.

## 11. Слабые решения и риски

- «1 million users», «25+ countries» и «50+ payment methods» не сопровождаются видимым источником или отчетным периодом.
- Testimonials показывают имена и инициалы, но не роль, источник и маршрут проверки.
- Конвертер 16 июля показывал last updated 04.07.2026; для live-looking финансовых данных это риск устаревшего состояния.
- Compliance богат по содержанию, но сосредоточен преимущественно в footer.
- CSS reduced-motion rules не найдены; canvas/video fallback не доказан.
- Fixed mobile Menu/Support занимает нижнюю безопасную область и перекрывает контент.
- Long-form структура требует много скролла без chapter wayfinding.
- Rive и видео увеличивают стоимость performance, QA и поддержки.

## 14. Reusable patterns

- `action-verb-spine` — 3–5 job-native действий как каркас всей истории.
- `interactive-transaction-rehearsal` — ограниченный selectable flow с понятным restart и статическим semantic twin.
- `proprietary-material-continuity` — собственный материал повторяется в brand и product layers.
- `campaign-module-protocol` — разные цветовые кампании внутри общей component contract.
- `trust-ladder` — интерфейс, карта, converter, testimonials и legal identity как разные доказательные типы; у Jeton полнота ступеней неодинакова.

## 15. Не копировать

Нельзя переносить логотип, коралловую скульптурную форму, конкретные 3D-сцены, видео, телефонные композиции, тексты, фотографии клиентов, карточный дизайн, флаги в исходной последовательности или Jeton color naming. Допустимы только абстрактные правила: task verbs, material continuity, selectable product rehearsal и governed campaign modules.

## 16. Уроки для будущего плагина DesignPro+

1. Сначала выделить 3–5 реальных действий продукта; каждое слово обязано иметь distinct task, UI state и outcome.
2. Emotional hero не обязан быть product proof, если роль явно классифицирована, а интерфейсное доказательство появляется позже.
3. Интерактивный walkthrough должен быть user-controlled, bounded и семантически доступным без canvas.
4. Собственный material world дает индивидуальность только при повторении минимум в трех системных слоях.
5. Кинематографичность не повышает trust автоматически: scale claims, testimonials и compliance оцениваются отдельно.
6. Live-looking rate, fee или availability data требует source, timestamp, refresh contract и stale/error state.
7. Fixed utility dock требует safe-area audit на каждой смысловой главе, а не только в hero.
8. Для regulated consumer product compliance следует распределять по моментам принятия решений, а не складывать только в footer.

## 17. Источники и ограничения

Источники: публичная главная Jeton, desktop/mobile screenshots, DOM и computed-style inspection, interaction test пятишагового flow, stylesheet motion audit, overlay audit и footer/legal text. Отборные изображения находятся в `evidence/screenshots/`, сырой сбор — в `.cloner-worktrees/jeton-com/docs/research/jeton.com/`.

Исследование не проверяет финансовую надежность Jeton, юридическую достаточность текста, безопасность приложения или истинность пользовательских и масштабных заявлений. Network transfer totals через выбранную поверхность не были доступны. Истинный `prefers-reduced-motion` runtime не удалось эмулировать надежно; вывод ограничен отсутствием найденных CSS-правил и активностью медиа в обычном режиме.
