# Feastables — compact evidence note

- Source ID: `feastables-com`
- URL: https://feastables.com/
- Captured: 2026-07-24
- Reviewed: 2026-07-24
- Full report SHA-256: `fa029248b5c4f576a773dc9216ff6e491295510eb976826287ba4a49dc366e7f`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Feastables заслуживает включения в библиотеку как сильный пример потребительского бренда, где разнородные продуктовые кампании удерживаются единым poster-module protocol. Толстые черные контуры, насыщенные поля, стабильные CTA-роли, упаковочная фотография и горизонтальные product rails дают каждому запуску собственный характер, не разрушая общий магазин.

Сайт слабее как эталон доказательного и доступного ecommerce. Главные предложения часто встроены в изображения, meaningful `h1` на homepage отсутствует, а на внутренних маршрутах он фактически сведен к 1×1 px. Сравнение `Us` и `Them` не называет baseline, reduced-motion не останавливает CSS-маркизы, fixed `JOIN THE CREW!` перекрывает контент, а mobile menu и FAQ не сообщают программно свое состояние. Поэтому в библиотеку следует переносить modular campaign governance и связь playful identity с отдельным trust route, но не текущую семантику, claim architecture или motion implementation.

## 10. Сильные решения

1. **Наблюдаемая campaign grammar сохраняет бренд при высокой вариативности.** Разные продукты и коллаборации меняют artwork и цвет, но сохраняют основные semantic roles; полный variant/exception contract не проверен.
2. **Poster-card commerce выглядит согласованным в проверенных состояниях.** Loud identity не скрывает product name, price и transaction action внутри карточек, но все color/crop/contrast variants не были охвачены.
3. **Mobile сохраняет горизонтальный product browse.** Это осознанное преобразование, а не сломанная desktop-сетка.
4. **Trust вынесен в отдельную глубину.** Ethical route содержит named programs, партнерские ссылки, датированные Field Notes и FAQ.
5. **PDP предоставляет несколько путей действия.** Покупка, store finder и nutrition information находятся в одном task context.
6. **Variant и quantity controls имеют распознаваемые имена и состояния.**
7. **Playful identity не полностью замещает серьезную тему sourcing.** Для нее создан отдельный first-party evidence route; это не подтверждает полный risk-reframing contract.
8. **Marketing collection показывает first-party Privacy Policy и Terms.** Controller, purpose и retention contract в этом исследовании полностью не проверены.

## 11. Слабые решения и риски

1. **Primary propositions встроены в изображения.** Heading tree не соответствует видимой информационной иерархии.
2. **Сравнение `Us`/`Them` не атрибутировано.** Нет named comparator, sample, source, date или scope.
3. **Reduced motion не останавливает marquee/fade.**
4. **Fixed crew CTA перекрывает активный контент.**
5. **Mobile menu state не сообщается программно**, background actions остаются доступны в inventory.
6. **FAQ disclosure state не сообщается через `aria-expanded` и ownership relation.**
7. **Nutrition overlay не экспонирует `dialog` и `aria-modal`.** Hidden mounted close control наблюдался, но tab-order defect не доказан.
8. **Некоторые image alts технические:** `hidden card`, `card:hover`.
9. **Slider labels используют zero-based implementation index.**
10. **Social proof не проверен независимо.** Retailer logos, rating, review count и partner affiliations остаются first-party assertions в рамках этого исследования.
11. **Console содержит JSON, localization и MutationObserver warnings.** Видимого outage не было, но интеграционная хрупкость существует.
12. **Production burden высокий:** сезонные collaborations, packaging media, textures, video и длинная campaign sequence требуют постоянного QA.

## 14. Reusable patterns

### Candidate campaign module protocol

Разрешать продуктовым кампаниям собственные цвета и artwork только внутри стабильных ролей: primary message, product asset, transaction action, optional proof и responsive crop. На Feastables это направление наблюдается, но полный light/dark, exception и crop contract не подтвержден.

### Candidate poster-card commerce ecosystem

Сочетать толстый outline, насыщенный surface и display type с обязательным transactional минимумом: product name, price/state и однозначный action. Декоративный слой не должен подменять semantic text; требуется отдельный contrast/localization/crop audit всех variants.

### Routed serious proof as an observed variant

Игровой homepage может вести к отдельной глубине с named programs, датами, партнерами, ограничениями и FAQ. Feastables показывает этот handoff, но не доказывает named-friction и real-risk-state requirements существующего `playful-risk-reframing`.

### Horizontal rail with semantic controls

На mobile можно сохранять product rail, если он не создает document overflow, карточки имеют самостоятельные names/actions, а controls описывают destination, а не технический индекс.

### Claim-to-evidence handoff

Короткий comparison или sourcing claim должен вести к traceable baseline и evidence route. Generic `Them` не является достаточным comparator definition.

## 15. Не копировать

- Feastables, MrBeast и partner trademarks;
- Super Mario и другие character collaborations;
- packaging design, campaign copy и proprietary product photography;
- точные poster compositions, paper textures, mascot/character artwork и color sequences;
- тексты `WARNING`, `Us`/`Them`, sourcing mission и Field Notes;
- retailer logos и affiliation presentation без собственного соглашения;
- точную animation choreography;
- product, nutrition, ethics и comparison claims.

Переносимы только абстрактные правила module governance, semantic commerce cards, claim attribution и routed proof depth.

## 16. Уроки для будущего плагина DesignPro+

1. **Image-led hero обязан иметь semantic equivalent.** Плагин должен сравнивать visual proposition с heading tree и text fallback.
2. **Campaign freedom начинается после определения module contract.** Shared roles, gutter, CTA, outline и responsive crop фиксируются до вариативного artwork.
3. **`Us versus Them` требует attributable baseline.** Generic opponent должен блокировать positive claim verdict.
4. **Playful tone не считается risk reframing без полного contract.** Нужны named friction, real risk/control states, plain-language limitations и evidence route.
5. **Reduced-motion проверяется во времени.** Наличие media query не заменяет frame comparison для marquee, fade и runtime animation.
6. **Fixed conversion layer требует collision audit.** Проверяются top/middle/bottom, 320/390 px, overlays и клавиатурные состояния.
7. **Disclosure control должен иметь role/name/state/ownership.** Визуально раскрытый FAQ без программного состояния не считается завершенным.
8. **Slider controls называются по содержанию.** Zero-based slide number — слабый fallback, особенно при длинном ассортименте.
9. **Trust depth не исправляет слабую claim attribution на homepage.** Каждый слой оценивается отдельно.
10. **Policy links — только начало collection contract.** Нужно также подтвердить controller, purpose и retention.
11. **Media budget включает maintenance.** Сезонные кампании создают не только launch cost, но и crop, alt, localization, performance и archival burden.
12. **Visual-language taxonomy нельзя расширять из желания назвать стиль.** Односайтовый вариант остается candidate/low до независимого источника.

## 17. Источники и ограничения

Источники:

- https://feastables.com/
- https://feastables.com/products/peanut-butter-cups
- https://feastables.com/pages/ethicalsourcing
- https://feastables.com/pages/our-cocoa-story
- desktop/mobile/narrow screenshots, accessibility snapshots, computed styles, media inventory, console evidence и reduced-motion frame comparison от 2026-07-24.

Ограничения:

- checkout, purchase, account, subscription, payment и post-purchase не проверялись;
- формы и marketing opt-in не отправлялись;
- cookie/storage и post-consent script state не инспектировались;
- tablet screenshot не выполнялся;
- retailer, rating, partner, ingredient, nutrition, ethics и superiority claims не проверялись независимо;
- direct fresh-tab PDP дал browser-client `ERR_BLOCKED_BY_CLIENT`, но routed navigation успешно открыла тот же URL;
- фактический keyboard reachability скрытого nutrition control не доказан;
- localization matrix, screen-reader announcement и все carousel clones не проверялись;
- desktop filenames содержат label 1440×900 при content area примерно 1425×891;
- сайт и ассортимент могут измениться после даты захвата;
- анализ разрешает абстракцию принципов, но не копирование бренда, artwork, текста или proprietary assets.
