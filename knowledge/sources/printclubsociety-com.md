# Print Club Society — compact evidence note

- Source ID: `printclubsociety-com`
- URL: https://www.printclubsociety.com/
- Captured: 2026-07-15
- Reviewed: 2026-07-16
- Full report SHA-256: `07b3c31fad8d33dfe33869077a8e8ac130dcb903be74a5900fcc81cba1b203a2`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сильный образец архетипа **curated cultural directory**. Print Club Society превращает каталог в редакционное издание: поиск соседствует с манифестом, featured listing становится досье, категории выглядят как оглавление, а metadata — как музейная атрибуция. Сайт заслуживает включения в библиотеку, но его авторитет зависит от свежести данных: майская редакционная рамка в июле, пустая категория и несогласованные счётчики подрывают именно то доверие, которое визуальная система строит.

## 10. Сильные решения

1. **Curation as interface:** отбор выражен всей архитектурой, а не одним бейджем.
2. **Featured dossier:** один листинг получает глубину журнала и одновременно обучает формату каталога.
3. **Provenance metadata:** место, год, выпуск, студия и цена превращают карточку в документ.
4. **Taxonomy as contents page:** категории читаются как культурная система, а не фильтры магазина.
5. **Dual-channel typography:** serif создает авторитет, mono ведет учет и навигацию.
6. **Low-tech materiality:** индивидуальность без WebGL и тяжелого motion production.
7. **Two-sided conversion rhythm:** collector discovery и operator acquisition разделены.
8. **Mobile menu as editorial index:** мобильная навигация не выглядит технической заглушкой.

## 11. Слабые решения и риски

- На дату 2026-07-15 homepage продолжает называться The May Dispatch и показывает May 2026.
- «See all 60 clubs» не согласуется с суммой шести отображенных category counts: 9 + 1 + 5 + 3 + 3 + 0 = 21.
- Категория Everyday & Object показывает 0 clubs и выглядит как незаполненная таксономия.
- Featured card сообщает 0 reviews, что ослабляет social proof.
- Нет reduced-motion правил при marquee и scroll reveals.
- Muted ink плюс reveal opacity может временно создавать низкий контраст.
- Mobile-поток превышает 13.8 тыс. px.
- Long-form dossier замедляет путь пользователя, который пришел только искать.
- Curatorial authority конфликтует с платным featured placement, если критерии ранжирования непрозрачны.

## 14. Reusable patterns

- **Curator-voice-as-trust:** редакционная позиция объясняет критерий выбора.
- **Featured editorial dossier:** один объект раскрывается глубже каталога.
- **Taxonomy-as-contents-page:** категории получают культурное имя, descriptor и count.
- **Artifact provenance card:** визуальный объект сопровождается происхождением и выпуском.
- **Paper-archive materiality:** бумажность строится через палитру, правила и типографику.
- **Dual-audience marketplace funnel:** разные conversion chapters для спроса и предложения.
- **Scroll-staged editorial reveal:** медленное проявление поддерживает метафору, если есть static fallback.
- **Dual-channel typography:** подтвержден второй независимый источник.

## 15. Не копировать

Логотип и название Print Club Society, тексты манифеста, фотографии Egypt Print Club, названия клубов, редакционные статьи, точную айдентику досье, платные tier claims и proprietary font files. Нельзя переносить curatorial claims и count metadata без собственной процедуры отбора и актуальных данных.

## 16. Уроки для будущего плагина DesignPro+

1. Добавить archetype curated-cultural-directory.
2. Разрешать curator-led направление только при наличии критериев отбора и ответственного content owner.
3. Для directory archetype требовать taxonomy coverage и проверку count integrity.
4. Разделять collector/member и supplier/operator conversion paths.
5. Добавить provenance как самостоятельный proof mode для физических и культурных объектов.
6. Разрешать archival materiality без тяжелых визуальных эффектов.
7. Проверять editorial freshness: дата выпуска, latest content и сезонная рамка.
8. Скрывать или объяснять пустые категории.
9. Для scroll reveal и marquee требовать reduced-motion/static fallback.
10. Проверять конфликт между редакционным отбором и платным продвижением.
11. Повысить dual-channel-typography до supported/medium после независимого подтверждения во втором домене.
12. В scorecard каталогов учитывать data completeness, taxonomy integrity и content operations cost.

## 17. Источники и ограничения

Проверены live DOM, computed styles, desktop/mobile section screenshots, мобильная навигация, sticky header, scroll reveals, marquee, asset inventory и accessibility signals. Обнаружено 141 resource entry: 18 scripts, 13 images, 5 fonts, 1 stylesheet, 104 other/API и 1 inline SVG; canvas и video отсутствуют. Видимых unnamed buttons/links не найдено, lang=en, reduced-motion rules=0. Search submission, sign-in, newsletter subscription и внешние club links не активировались, чтобы не создавать побочных действий. Category-count mismatch основан на видимых homepage counts и может означать либо неполную классификацию, либо несинхронизированные данные; это требует продуктовой проверки.

### Temporal review — 2026-07-16

Повторная live-проверка подтвердила не только визуальную устойчивость archival editorial системы, но и сохранение операционных рисков. Homepage по-прежнему называется **The May Dispatch**, featured dossier и latest editions остаются **May 2026**, заявлено **See all 60 clubs**, а шесть видимых счетчиков по-прежнему дают `9 + 1 + 5 + 3 + 3 + 0 = 21`; категория Everyday & Object остается пустой. `prefers-reduced-motion` rules снова не обнаружены. Следовательно, freshness, taxonomy integrity и motion fallback — устойчивые ограничения, а не ошибка первого захвата. Evidence: `reference-library/reviews/evidence/2026-07-16-print-club-home.png`.
