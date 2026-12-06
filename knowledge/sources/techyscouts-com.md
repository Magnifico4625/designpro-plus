# Techy Scouts — compact evidence note

- Source ID: `techyscouts-com`
- URL: https://www.techyscouts.com/
- Captured: 2026-07-17
- Reviewed: 2026-07-17
- Full report SHA-256: `33c1a9685bb4fe89a3884a4c3ba07ea50651a7002eeb5ee313efc056ad85f1fc`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения в DesignPro+ как один из самых сильных примеров цельного авторского мира. Это не набор эффектных блоков: зернистый космос, аналоговые предметы, вырезанные персонажи, глаза, рты, планеты и физические карточки образуют единую визуальную грамматику от hero до формы.

Особенно полезен контраст между очень высокой оригинальностью и реальными системными рисками. Кейсы содержательнее типового agency portfolio, но не показывают точные периоды и источники данных. Сайт заявляет совместимость с WCAG 2.2 AA, однако reduced-motion тест блокирует доступ к кейсу на экране загрузки. Поэтому итоговая оценка:

- визуальная оригинальность: высокая;
- системная целостность: высокая;
- доказательность: средняя;
- accessibility: высокий риск;
- стоимость реализации и поддержки: экспериментальная.

## 10. Сильные решения

### Единый authored world

Все разделы принадлежат одной материальной вселенной. Это сильнее, чем независимые «креативные» иллюстрации на каждом экране.

### Semantic prop mapping

Объекты не полностью случайны:

- case metrics вращаются вокруг black hole;
- testimonials становятся реальными карточками голосов;
- CTA использует луну;
- аудит связан с launch/motel scene;
- insights получают визуальную метафору мышления.

### Controlled grid escape

Семантический контент остаётся внутри контейнера, а artwork получает право нарушать его. Такой порядок делает экспериментальный дизайн поддерживаемым.

### Responsive world preservation

Mobile не теряет характер. Вместо удаления айдентики меняется композиционная логика.

### Metric-first case catalog

Карточка сразу показывает проблему и три результата, а затем ведёт в detail route. Это значительно сильнее generic logo wall.

### First-party policy architecture

Формы сопровождаются собственными privacy и terms routes. Privacy policy называет controller, категории данных, цели, sharing, storage, контакт и дату обновления.

## 11. Слабые решения и риски

### Reduced-motion блокирует контент

На проверенном case route `prefers-reduced-motion: reduce` оставляет пользователя на loader. Это критический defect.

### Accessibility promise не подтверждён состояниями

Accessibility statement заявляет стремление к WCAG 2.2 AA, но:

- desktop mega-menu не имеет `aria-expanded`/`aria-controls`;
- закрытые панели используют opacity/pointer-events без явного accessibility state;
- mobile toggle не публикует open state;
- открытое mobile menu не делает main inert;
- decorative eyeball попадает в accessible names.

### Outcome attribution

Кейс показывает реальные YoY denominators, но не:

- точные даты;
- analytics property/source;
- report owner;
- capture date;
- доказанные lead/booking counts.

Фраза о росте bookings выходит за пределы опубликованных данных.

### Scale claim без governance

“Trusted by 300+ clients” не содержит counted entity definition, reporting date или публичный источник.

### Copy integrity

В CTA написано “project sore” вместо “project soar”. Для агентства design/SEO/ADA это заметный coherence defect.

### High recurring cost

Система требует поддержки:

- collage art library;
- 14 responsive video states;
- canvas;
- GSAP choreography;
- четырёх fonts;
- CMS mapping;
- legal content;
- route-level regression.

## 14. Reusable patterns

### `surreal-collage-world-continuity`

Создать одну authored material world и назначить каждой секции новые props/characters внутри общей системы освещения, зерна, палитры, масштаба и motion.

Условия:

- мир соответствует голосу бренда;
- есть owned/licensed library;
- существует chapter-to-object map;
- semantic HTML остаётся полным;
- есть mobile crop и static fallback.

### `proof-card-orbit`

Представлять отзывы и кейсы как физические карточки с небольшими наклонами и пространственной иерархией вокруг смыслового центра.

Условия:

- каждая карточка остаётся читаемой и маршрутизируемой;
- metrics проходят governance;
- rotation не разрушает comparison;
- mobile получает нормальный порядок;
- декоративный центр не заменяет proof.

### `trust-ladder`

Tenure → scale → testimonials → case catalog → detailed case → contact. В этом сайте лестница работает, но требует усиления источников.

## 15. Не копировать

Нельзя переносить:

- логотип Techy Scouts;
- конкретных alien/astronaut/mouth/eyeball персонажей;
- collage compositions;
- тексты и claims;
- client images и testimonials;
- grain assets;
- case metrics;
- CTA wording;
- брендовую красно-жёлтую комбинацию как готовую айдентику.

Переносится только абстрактный метод: authored world, semantic prop mapping, controlled grid escape и proof-object choreography.

## 16. Уроки для будущего плагина DesignPro+

1. До выбора «сюрреалистического» направления плагин должен проверить brand permission: может ли категория позволить playful weirdness.
2. Для authored world нужен обязательный `world bible`: material, object families, light, grain, scale, motion, crop и semantic role.
3. Asset originality оценивается отдельно от layout originality.
4. Proof objects не освобождаются от period/source/owner/attribution.
5. Reduced-motion тест запускается до load на homepage, cases, contact и всех route templates.
6. Loader не может быть единственным переходом к content state.
7. Accessibility claim или ADA service включает обязательный behavioral audit.
8. Decorative icon alt не должен загрязнять имя действия.
9. First-party privacy architecture является частью conversion design.
10. Визуальная оригинальность не может компенсировать copy defect, accessibility failure или unsupported outcome.

## 17. Источники и ограничения

Источники:

- live homepage;
- live case-study catalog;
- live orthodontic SEO case;
- live contact page;
- live privacy policy;
- live accessibility statement;
- DOM и computed-style inspection;
- desktop/mobile screenshots;
- pre-load reduced-motion emulation;
- runtime/module inspection.

Ограничения:

- формы не отправлялись;
- Google Reviews destination не открывался как внешний side-effect route;
- Lighthouse и сетевой byte audit не запускались;
- case analytics source не был доступен;
- client identity в inspected case anonymized;
- normal-motion screenshot case detail был ненадёжен из-за динамического capture; DOM evidence и отдельный reduced-motion loader screenshot сохранены;
- keyboard focus trap требует дополнительной проверки реальным assistive technology.
