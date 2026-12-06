# ClickUp — compact evidence note

- Source ID: `clickup-com`
- URL: https://clickup.com/
- Captured: 2026-07-16
- Reviewed: 2026-07-16
- Full report SHA-256: `0907f67ece456c00e6c2817411790a27d2628eacf0f9cb2375b2610c9ce9552e`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения в библиотеку. Его главная сила — не отдельная модная стилистика, а управление огромной продуктовой широтой через смену режимов доказательства: интерфейс, capability matrix, человеческая AI-метафора, функциональные демонстрации и enterprise proof. Самая оригинальная сцена — маска Super Agent: она превращает обещание «AI усиливает человека» в физически понятное состояние до/после.

Цена качества высока. Страница длинная, тяжелая по media/runtime, содержит множество конкурирующих доказательств и не обеспечивает полноценный reduced-motion fallback для главной desktop-сцены. Это референс для выборочного синтеза, а не модель для буквального воспроизведения.

## 10. Сильные решения

- Символический объект превращается в изменение состояния человека, а не просто пролетает поверх фотографии.
- Для mobile подготовлен отдельный composite asset, а не уменьшенная копия desktop pin-сцены.
- Реальный интерфейс появляется до абстрактной AI-метафоры и удерживает category signal.
- Белый продуктовый shell и темные campaign-главы дают управляемый контраст.
- Platform breadth раскрывается несколькими типами proof: интерфейс, сценарии, award badges, customer logos и enterprise features.
- Три шрифтовые роли функционально разделены на editorial, UI и data.

## 11. Слабые решения и риски

- Главная mask-сцена не выключается при эмуляции reduced motion.
- `html lang` пуст, хотя видимый контент англоязычный.
- Mobile story около 12.7 тыс. px без постоянного section wayfinding.
- Масштаб страницы высок: 5440 DOM-элементов, 270 изображений, 166 inline SVG, 63 scripts, canvas и четыре iframe на момент захвата.
- Adoption и superiority claims — «5+ million teams», «100+ awards», «#1 most referenced», «like adding 15 full-time employees», «60% of work is lost» — требуют явного scope/source/period рядом с доказательством.
- Повторяющиеся carousel/award assets требуют проверки, что clones исключены из accessibility tree.
- Закрытые навигационные слои и mounted lazy content требуют отдельного focus/inert аудита; текущего evidence недостаточно для уверенного подтверждения.
- Слишком буквальное повторение этой страницы приведет к дорогому набору campaign-модулей без единой продуктовой необходимости.

## 14. Reusable patterns

### Scroll-aligned symbolic overlay

Отдельный символический слой фиксируется и масштабируется до точного совмещения с человеческим или продуктовым subject layer. Прием работает, если итоговое совмещение означает изменение состояния.

### Responsive final-state composite

Хрупкая desktop choreography заменяется на mobile единым статичным или легко анимируемым composite asset, сохраняющим семантический payoff.

### Stable platform shell with campaign chapters

Много-продуктовая страница сохраняет общие navigation/type/action roles, но выделяет стратегические главы собственной сценографией.

## 15. Не копировать

Нельзя переносить ClickUp logo, тексты, интерфейсные экраны, Super Agent mask, портрет, фирменный Brain mark, customer logos, award badges и конкретную magenta/cyan айдентику. Нельзя воспроизводить точную траекторию и композицию «маска на лице». В библиотеку переносится принцип семантически оправданного совмещения независимых слоев и responsive fallback.

## 16. Уроки для будущего плагина DesignPro+

1. Выбирать symbolic overlay только после формулировки transformation sentence: что объект означает до совмещения и что пользователь понимает после.
2. Требовать art-directed asset plan, alignment anchors и final composite до выбора scroll engine.
3. Для сложной desktop choreography проектировать mobile и reduced-motion states как самостоятельные режимы, а не как последующую оптимизацию.
4. Оценивать originality отдельно: уникальная mask-сцена не делает остальные SaaS-модули автоматически оригинальными.
5. Сохранять category-native interface proof раньше метафоры, чтобы эффект усиливал продукт, а не заменял его.
6. Для длинной platform homepage заранее выбирать route-to-proof: локальная навигация, progress, skip links или более жесткое сокращение.
7. Масштабные claims не повышают trust score без source, definition и reporting period.

## 17. Источники и ограничения

- Live homepage `https://clickup.com/`, desktop 1440×1000 и mobile 390×844.
- Захват: 2026-07-16, после отклонения необязательных cookies.
- Evidence: hero, product system, три стадии mask overlay, Brain, social proof и mobile composite.
- Автоматически собраны DOM/resource counts, heading map, font/color samples и mask-stage geometry; выводы сверены визуально.
- Reduced-motion проверен ранним `matchMedia` override до инициализации страницы: media query сообщал `true`, но mask pin/scale оставался активным. Это доказательство отсутствия JS-gate для сцены, но не полная системная accessibility-аудитория сайта.
- Performance score и юридическая достоверность маркетинговых claims не проверялись.
- Закрытые mega-menu/focus состояния и семантика carousel clones требуют целевого повторного аудита; они не объявлены подтвержденными нарушениями.
