# Rectura — compact evidence note

- Source ID: `rectura-com`
- URL: https://www.rectura.com/
- Captured: 2026-07-18
- Reviewed: 2026-07-18
- Full report SHA-256: `d8f49d31fda7f8ed433d353a67cafaa8c9b3dbb5037a27bdba7bd6fef27788b9`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Rectura заслуживает включения в библиотеку прежде всего как пример управляемого мультибрендового портфолио. Его сильнейшая идея — не пурпурный акцент и не отдельная анимация, а строгая нейтральная оболочка, которая позволяет показывать разные клиентские миры без потери родительской системности.

На главной агентство задаёт приоритет через ширину: ключевые проекты получают полноширинный модуль, остальные объединяются парами. На мобильном ширина перестаёт быть доступным сигналом, поэтому та же иерархия превращается в порядок следования. Это простой и сильный responsive-контракт.

Вторая ценная находка — отдельный проектный бриф, который последовательно квалифицирует тип работы, языки, бюджет и контекст клиента. Он выглядит как часть продукта агентства, а не как обычная контактная форма.

Оценку снижают неглубокие кейсы, несопровождаемый источник award-claim, неопределённый статус logo proof и существенный разрыв между визуальной аккуратностью и доступностью реализации.

## 10. Сильные решения

### Нейтральный shell для разнохарактерного портфолио

Строгие gutter, высоты, CTA и типографика позволяют клиентским проектам оставаться визуально разными. Система не превращается в хаотичную галерею.

### Приоритет через ширину

Полноширинные и половинные модули дают редакционную иерархию без badges и «featured» labels. Это подтверждает `unequal-media-mosaic` и `portfolio-promo-grid`.

### Реальные интерфейсы вместо абстрактных обещаний

Главная показывает мобильные приложения, биржевые интерфейсы, недвижимость, транспорт, branding и иллюстрацию. Даже без глубокого текста посетитель понимает диапазон outputs.

### Одно семейство, много уровней

Golos Text справляется с hero, editorial text, UI labels и form narrative. Получается спокойная, но не безликая система.

### Бриф как конверсионный продукт

Вместо короткой формы агентство заранее выясняет:

- тип проекта;
- языки;
- бюджет;
- компанию;
- контекст и задачу.

Это уменьшает неопределённость до контакта и помогает обеим сторонам понять fit.

### Category-native signals

Проекты, сервисная taxonomy, бюджетные диапазоны, multi-language intake и офисы работают как сигналы реального агентского процесса. Они убедительнее декоративной «creative agency» эстетики.

## 11. Слабые решения и риски

### Award claim без provenance

«Более 70 наград» повторяется дважды, но не связано с award body, категориями, годами, winning projects или внешним реестром. Claim повышает визуальную уверенность, но не proof confidence.

### Логотипы без relationship context

Reference page показывает 12 брендов и одинаковый набор тегов для каждого. Нет типа связи, периода, scope или маршрута в подтверждающий кейс. `labels-are-not-proof` подтверждён.

### Кейс как gallery, а не evidence stack

Kidolog и Borsa İstanbul содержат клиент, услуги, год, один абзац и изображения. Не хватает:

- исходной проблемы и ограничений;
- конкретной роли Rectura;
- процесса и решений;
- тестирования;
- результатов;
- attribution boundary;
- клиентского feedback.

### Published Lorem Ipsum

В Kidolog media видны placeholder-тексты. Даже если это старый дизайн-макет, они снижают доверие к case integrity.

### Семантика меню

Menu trigger — clickable `div` без role, keyboard contract, `aria-expanded` и `aria-controls`. Закрытый panel имеет `opacity: 0` и `pointer-events: none`, но не `aria-hidden`/`inert`; десять ссылок остаются в semantic tree.

### Дубли Swiper

В accessibility snapshot присутствуют 36 group records для 12 reference logos: оригинал и две серии clones. Duplicate groups не скрыты.

### Конкурирующие persistent utilities

На mobile одновременно видны header, bottom quote rail, chat и accessibility control. На case pages fixed previous/next rail перекрывает изображения.

### Недоступный budget selector

Восемь radio inputs на quote route не имеют id и label association. В accessibility snapshot значения отображаются как generic text, а не как именованные radio controls.

### Ошибка social route

Visible X и Instagram ведут на один Instagram URL. Это прямой destination mismatch.

### Ошибка consent runtime

На всех проверенных routes cookie-consent script выбрасывал `insertAdjacentElement: Unexpected token '<'`. По этому наблюдению нельзя утверждать, был ли tracking заблокирован или разрешён; можно утверждать, что runtime-state согласия требует проверки.

### Policy freshness

First-party KVKK page существует и содержит controller, purposes, transfer и rights. Не обнаружены review date и явный retention schedule.

## 14. Reusable patterns

### `campaign-module-protocol`

Разрешать каждому проекту свой color/media world только внутри стабильных module roles, gutter, CTA и responsive order.

### `portfolio-promo-grid`

Показывать вторичные работы как campaign modules, а не одинаковые thumbnail cards.

### `unequal-media-mosaic`

Использовать ширину модуля как честный сигнал приоритета, если mobile order сохраняет ту же иерархию.

### `structured-brief-qualification-journey`

Превращать service intake в последовательность решений: потребность → scope → язык/рынок → бюджет → контекст → consent → отправка.

Условия:

- каждый вопрос влияет на qualification или подготовку разговора;
- пользователь понимает стоимость раскрытия данных;
- optional/required states ясны;
- controls имеют нормальную семантику;
- policy links принадлежат data controller;
- можно вернуться и исправить ответы;
- форма не требует лишних данных до демонстрации value.

## 15. Не копировать

- Логотип Rectura.
- Фирменную пурпурную геометрию.
- Клиентские логотипы и изображения.
- Kidolog, Borsa İstanbul, İDO и другие project media.
- Тексты кейсов и формы.
- Конкретные бюджетные диапазоны.
- Утверждение о 70 наградах.
- Адреса, телефоны и контактные данные.
- Точный порядок проектов как часть агентской коммерческой стратегии.

Допустимо переносить только абстрактный shell/module/qualification contract.

## 16. Уроки для будущего плагина DesignPro+

### Выбирать parent-shell отдельно от project worlds

При portfolio-задаче плагин должен определить:

1. какие правила принадлежат родительскому бренду;
2. какие свойства могут меняться по проектам;
3. какие варианты full/half/stack разрешены;
4. как desktop priority переводится в mobile order.

Это исполняется через `campaign-module-protocol`, `portfolio-promo-grid` и `unequal-media-mosaic`.

### Проектировать intake как journey

Если service fit зависит от scope, языка, бюджета или организации, DesignPro+ должен предложить `structured-brief-qualification-journey`, а не автоматически генерировать короткую generic contact form.

### Не считать award count доказательством

Добавлено правило `award-claim-needs-verifiable-provenance`: award claim должен иметь body, category, year, winning work и source route.

### Проверять consent не только по наличию policy

Добавлено правило `consent-runtime-must-match-policy-state`: policy page не компенсирует runtime error в consent manager. Нужна матрица reject/essential/analytics/marketing/revisit.

### Разделять визуальную глубину и доказательную глубину кейса

Длинная gallery может быть красивой и информативной, но не становится `case-study-evidence-stack`, пока не содержит problem, scope, process, validation, outcomes и attribution.

### Fixed utility budget

Плагин должен рассматривать viewport space как бюджет. Header, chat, accessibility, bottom CTA и case navigation нельзя оценивать независимо: coherence audit должен измерять их сумму и коллизии.

### Localization QA — часть дизайн-системы

Опечатки в navigation и CTA нарушают строгий visual system сильнее, чем в менее дисциплинированной оболочке. Route, label, language и destination должны проверяться как один governed record.

## 17. Источники и ограничения

Источники:

- https://www.rectura.com/
- https://www.rectura.com/referanslar
- https://www.rectura.com/projeler/kidolog
- https://www.rectura.com/projeler/borsa-ist
- https://www.rectura.com/teklif-al
- https://www.rectura.com/aydinlatma-metni
- https://www.rectura.com/en
- https://www.rectura.com/en/get-quate

Инструменты:

- живой browser capture;
- DOM/accessibility snapshot;
- computed-style and geometry inspection;
- responsive viewport override;
- pre-load reduced-motion emulation;
- page asset inventory;
- console log inspection;
- manual screenshot review.

Ограничения:

- Сайт может измениться после 2026-07-18.
- Никакие формы не отправлялись.
- Не подтверждались договоры, разрешения на логотипы или награды вне опубликованного сайта.
- Не выполнялся screen-reader test реальным assistive software.
- Не измерялись Core Web Vitals и total transfer bytes.
- Reduced-motion тест подтверждает полноту sampled state, но не доказывает поведение всех Lenis/Swiper transitions.
- Ошибка consent runtime зафиксирована как наблюдение; влияние на фактическое включение analytics не установлено.
- Full-page homepage screenshot недостоверен из-за fixed/lazy capture; primary evidence — named section screenshots.
