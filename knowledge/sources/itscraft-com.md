# Craft — compact evidence note

- Source ID: `itscraft-com`
- URL: https://itscraft.com/
- Captured: 2026-07-16
- Reviewed: 2026-07-16
- Full report SHA-256: `530fc7f866ade265388bc73212a35d1980b76bd4137c154afb702d7c419b0d79`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Craft заслуживает включения как сильный пример **семантической метафоры, управляющей всей системой**. “Unearthing”, “cultivating”, roots, seeds и growth выражены одновременно ботаническим canvas, moss/leaf палитрой, editorial typography, копирайтингом и архитектурой двухстороннего сервиса. Это не декоративная тема: метафора объясняет механизм — создать условия, в которых талант и организация растут вместе.

## 10. Сильные решения

1. Метафора роста одинаково управляет словами, цветом, изображениями и motion.
2. Два intent-пути Hire/Move видны до объяснения деталей.
3. Quantified proof grid связывает брендовый promise с операционной эффективностью.
4. Service cards показывают различия через editorial media, а не одинаковые иконки.
5. Podcast и initiatives формируют реальную культурную инфраструктуру вокруг основной услуги.
6. Reduced-motion fallback сохраняет сообщение и останавливает autoplay media.
7. Parent design system остаётся цельным при сильной смене материалов между chapters.

## 11. Слабые решения и риски

- В июле 2026 года headline говорит `Salary & freelance rates guide available now`, но на видимой обложке указано `2025 GUIDE`.
- Метрика `17,000+ days of freelance this year` не показывает год или источник; другие точные проценты также не имеют visible methodology.
- Три видео autoplay/loop без доступного pause/stop, хотя reduced-motion их останавливает.
- Первичный normal-motion захват hero был почти пустым до завершения entrance; слабое устройство или ошибка canvas могут задержать главный смысл.
- Закрытые menu и три modal forms не имеют `aria-hidden` или `inert`; accessibility snapshot видит их controls, хотя pointer events отключены.
- На странице не обнаружен `<main>` landmark.
- 50 из 54 изображений имеют пустой alt. Большая часть декоративна, но podcast/profile и guide media требуют отдельной проверки назначения.
- Mobile service chapter очень длинный, а локальных skip/progress anchors нет.

## 14. Reusable patterns

- Semantic metaphor system.
- Dual-audience marketplace funnel.
- Compact quantified credibility bridge.
- Community program as domain authority.
- Floating utility header across material worlds.
- Editorial service stories with equal intent but varied media.
- Reduced-motion media freeze.

## 15. Не копировать

Логотип Craft, тексты, ABC Arizona fonts без лицензии, ботанические исходники, podcast portraits/videos, метрики, salary-guide artwork и точную “Unearthing” сцену. Переносится принцип semantic coherence, но новая метафора должна быть выведена из другого продукта.

## 16. Уроки для будущего плагина DesignPro+

1. Проверять, связывает ли выбранная метафора product mechanism, copy, media, palette и motion.
2. Для двустороннего сервиса разводить intent-пути раньше общей истории.
3. Не повышать trust score точной метрикой без периода, методологии или источника.
4. Owned-community content считать proof только при явной связи с основной компетенцией.
5. Reduced motion не заменяет pause control для autoplay media в обычном режиме.
6. Off-canvas menu и modal forms должны быть inert/aria-hidden в закрытом состоянии.
7. На mobile измерять стоимость последовательного stacking и добавлять локальную навигацию при чрезмерной длине.
8. Hero с delayed canvas entrance обязан иметь немедленный text-first failure state.
9. Автоматически проверять годы на обложках, seasonal labels и выражения `this year`.

## 17. Источники и ограничения

Живая homepage, accessibility/DOM snapshots, computed styles, desktop/mobile screenshots, hover state, menu state, asset inventory и эмуляция reduced motion. Зафиксированы WordPress/custom theme, 70 observed images, 3 videos, 2 font resources, 1 canvas, 11 inline SVG и 44 найденных reduced-motion CSS rules. Не проверялись вакансии и формы отправкой, права на медиа, достоверность метрик, relationship permissions, backend recruitment service и внутренний код compiled theme bundles.
