# Slash — compact evidence note

- Source ID: `slash-com`
- URL: https://www.slash.com/
- Captured: 2026-07-15
- Reviewed: 2026-07-15
- Full report SHA-256: `9ef32033206bd70fb458995e8ecb63db060262af624e6c3e13ab33331ac14d54`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт заслуживает включения в библиотеку как сильный пример направления **dark editorial fintech**. Его главная ценность не в черном фоне или serif-заголовках по отдельности, а в согласованном соединении четырех задач: финансовое доверие, продуктовая сложность, премиальная выразительность и доказательства масштаба.

Это хороший референс для зрелого B2B-продукта с реальными цифрами, клиентскими историями и большим количеством возможностей. Он плохо подходит молодому продукту без доказательств: без настоящих метрик, клиентов и качественных продуктовых изображений та же композиция будет выглядеть декоративной и недостоверной.

## 10. Сильные решения

1. **Interface-as-atmosphere hero.** Продуктовый интерфейс одновременно доказывает реальность продукта и создает визуальную сцену.
2. **Layered trust architecture.** Доверие строится на протяжении всей страницы.
3. **Editorial/product typography pairing.** Serif отвечает за бренд, sans — за точность и интерфейс.
4. **Unequal media mosaic.** Инструменты не превращены в одинаковые карточки.
5. **Evidence before conversion.** Финальный CTA появляется только после продукта, безопасности, pricing и FAQ.
6. **Real media.** Видео и продуктовые изображения несут смысл, а не служат декором.
7. **Controlled accent economy.** Один теплый световой язык проходит через финансовую визуализацию и мелкие акценты.

## 11. Слабые решения и риски

- Страница очень длинная: около 12 тысяч пикселей на desktop и почти 15 тысяч на mobile.
- 55 script-ресурсов, 45 изображений, 6 видео и 4 canvas создают высокую техническую стоимость.
- Серые подписи на почти черном фоне требуют отдельной WCAG-проверки.
- Живой счетчик представлен множеством digit-узлов и создает шум в accessibility tree.
- Полноэкранные fixed-слои ломают обычный stitched screenshot workflow.
- Сложная Rive-навигация показала ошибку в текущем браузерном сеансе.
- Большое количество юридических сносок усложняет чтение hero и продуктовых блоков.
- Без настоящих customer stories, metrics и сильных product visuals шаблон потеряет убедительность.

## 14. Reusable patterns

### Product interface as environmental background

Использовать реальный интерфейс как большую сцену под текстом, затемнить его vignette и оставить читаемый focal area.

### Trust ladder

Распределять доказательства по странице: logos → customer story → metrics → security → partners → FAQ.

### Serif narrative + sans operational layer

Выразительный шрифт использовать только для смысловых утверждений, нейтральный sans — для продукта, цифр и действий.

### Unequal capability mosaic

Размер блока определяется важностью и типом media, а не требованием сделать все карточки одинаковыми.

### Compact metric bridge

Короткая полоса метрик может соединять две длинные narrative-секции и менять ритм страницы.

### Split editorial FAQ

Крупный editorial-заголовок слева, компактный функциональный accordion справа; на mobile — последовательный stack.

## 15. Не копировать

- логотип Slash;
- банковский dashboard и его конкретные данные;
- клиентские логотипы, лица, истории и видео;
- точные тексты, тарифы, метрики и юридические заявления;
- IvyPresto-файлы без проверки лицензии;
- уникальные Rive/canvas-анимации;
- партнерские и investor assets.

В будущие проекты переносить только абстрактные композиционные и продуктовые принципы.

## 16. Уроки для будущего плагина DesignPro+

1. Сначала определить, есть ли у продукта реальные proof assets; только затем разрешать trust-heavy направление.
2. Оценивать не только стиль, но и стоимость media production.
3. Отдельно классифицировать hero по роли интерфейса: isolated mockup, split visual или environmental background.
4. Добавить `trust ladder` как самостоятельный page-architecture pattern.
5. Запрещать равномерные карточки, когда контент имеет разную важность и media type.
6. Для сложных motion-сайтов требовать fallback при ошибке canvas/Rive.
7. Сохранять section screenshots: full-page screenshot ненадежен при fixed visual layers.
8. В скоринг включить evidence readiness, accessibility risk и media-production cost.

## 17. Источники и ограничения

Использованы live DOM, computed styles, desktop/tablet/mobile viewports, section screenshots, click/hover/scroll проверки и браузерный asset inventory.

Сохранено 98 ассетов; 10 запросов завершились ошибками. Три из них — customer MP4 с `cdn.slash.com`, остальные — tracking/non-content endpoints. Полный visual clone не создавался: цель этого пилота — исследовательская база для будущего плагина DesignPro+. Dropdown navigation остался частично неподтвержденным из-за ошибки live Rive/View Model.
