# Alan — compact evidence note

- Source ID: `alan-com`
- URL: https://alan.com/en
- Captured: 2026-07-20
- Reviewed: 2026-07-20
- Full report SHA-256: `407adf696ed0b08a3f8211484cbd2896142cf76436b4bf74a02d17db69eb1b51`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Alan заслуживает включения в библиотеку как сильный пример того, как сделать регулируемую и тревожную категорию человеческой, не превращая её в обычный «весёлый SaaS». Маскот — не наклейка в hero: он последовательно становится врачом, проводником по трём составляющим продукта, prevention-companion и оператором поддержки. Реальные люди, reimbursement UI, медицинский chat и финансовые маршруты удерживают историю рядом с продуктом.

Самый ценный урок — система ролей персонажа. Один owned asset создаёт память, склеивает длинную страницу и переводит абстрактную интеграцию care/prevention/insurance в узнаваемые главы.

Но доказательная дисциплина уступает арт-дирекшену. У многих клинических и операционных метрик нет периода, знаменателя или методологии; английский Trust Center частично отправляет во французский документ; reduced-motion не найден; mobile menu не закрывается Escape и не сообщает expanded state; в консоли повторяется hydration error React.

## 10. Сильные решения

### Mascot as a service-role system

Один персонаж меняет профессию и окружение вместе с активной главой. Это помогает объяснить экосистему без новой метафоры для каждого сервиса.

### Human + mascot + UI composite

Hero одновременно показывает человека, care companion, reimbursement и prevention actions. Смысл интеграции считывается до подробного текста.

### Serious editorial pause

Письмо CEO снижает рекламную скорость и создаёт персональную ответственность до больших claims.

### Category-native proof vocabulary

Medical chat, reimbursement time, physiotherapy, glasses, regulatory capital и ACPR делают категорию узнаваемой даже без логотипа.

### Layered regulated trust

Business Model, Financial Solidity, Trust Center, legal footer и SFCR дают несколько независимых маршрутов для employer, member и regulator decisions.

## 11. Слабые решения и риски

### Clinical claims without clinical scope

Фразы и метрики вроде:

- medical chats “each equal to a doctor’s visit”;
- industry-leading AI accuracy;
- 95% good/excellent AI chat ratings;
- 80% reduced or disappeared pain;
- 50% avoided in-person consultation;
- live in good health to 100

не показывают population, intervention definition, denominator, period, comparator и review method. Satisfaction и self-report не должны выглядеть как clinical equivalence.

### Anonymous social proof

“Happy Member since 2018/2019” не даёт имени, источника, даты сбора, cohort или permission context.

### Trust localization gap

Английский Trust Center ведёт Alan Security Statement на французский маршрут. Footer contact также направляет на французский help route.

### Motion accessibility

Reveal/scale systems не имеют найденной reduced-motion политики.

### Mobile menu semantics

Expanded state не объявляется; Escape не закрывает sheet.

### Image semantics

Большинство проверенных изображений имели пустой alt, включая человеческие и продуктовые media. Часть может быть декоративной, но политика выглядит слишком общей.

### Runtime stability

Minified React error `#418` повторился на нескольких маршрутах; также зафиксированы linkResolver errors. Визуально страницы сохранились, но это delivery debt.

### Consent uncertainty

После отказа в cookie banner в DOM присутствовали analytics scripts. Это не доказывает отправку запросов; network-level consent audit не проводился.

## 14. Reusable patterns

### `mascot-guided-exploration-system`

Для каждого chapter определить:

1. пользовательский вопрос;
2. роль персонажа;
3. product или proof carrier;
4. новую позу и реквизит;
5. mobile crop;
6. декоративную/семантическую alt policy;
7. доказательство, сохраняющееся без маскота.

### `playful-risk-reframing`

Friendly layer может снизить входной страх, только если рядом существуют:

- точные risk statements;
- user control;
- failure and limitation states;
- регулируемый источник;
- прямой technical/legal route.

### `trust-ladder`

Alan расширяет ladder для регулируемого consumer health:

product scene → member outcome → operating model → financial solidity → regulator → governed document.

## 15. Не копировать

Не переносить:

- Alan name и logo;
- marmot character;
- exact violet/peach identity;
- proprietary photography and compositions;
- reimbursement notification;
- prevention chips;
- CEO letter and signature;
- member metrics;
- country jokes;
- legal text;
- business-model wording.

Можно переносить абстракции: character role map, human/mascot/UI composite, serious editorial pause, multi-route regulated trust и claim-to-evidence audit.

## 16. Уроки для будущего плагина DesignPro+

### Promote `mascot-guided-exploration-system`

Process Academy и Alan подтверждают приём в двух независимых доменах. Плагин должен запрашивать не “нужен ли маскот”, а:

`chapter → user anxiety → character role → prop → proof carrier → fallback`.

### Promote `playful-risk-reframing`

Slush и Alan показывают применимость в self-custody finance и regulated health. Friendly material допустим только после risk/evidence inventory.

### New rule: `health-outcome-claim-needs-clinical-scope`

Каждый clinical outcome, equivalence или accuracy claim должен иметь:

- population;
- intervention;
- outcome definition;
- denominator;
- period;
- comparator;
- evidence source;
- medical owner;
- review date;
- jurisdiction;
- limitation and escalation path.

### Extend regulated workflow mapping

Разные красивые главы care/prevention/insurance ещё не создают proof map. Для каждой нужны governed source, limitation, owner и decision supported.

### Character originality is a production contract

Плагин не должен предлагать mascot-led направление, если нет owned character, достаточного числа ролей, responsive crops и бюджета на последовательное развитие системы.

## 17. Источники и ограничения

Источники:

- https://alan.com/en
- https://alan.com/en/business-model
- https://alan.com/en/financial-solidity
- https://alan.com/en/trust-center
- https://alan.com/en/privacy

Инструменты:

- live browser inspection;
- desktop/mobile screenshots;
- DOM and computed-style audit;
- stylesheet motion search;
- mobile-menu keyboard check;
- console log inspection;
- local cloner research workspace.

Ограничения:

- country sales funnels and authenticated member app не проверялись;
- формы, medical chat и booking не запускались;
- clinical, financial and member claims не подтверждены независимо;
- cookie consent не проверялся по network requests;
- reduced motion оценён по доступному CSS, без pre-load media emulation;
- image alt audit был выборочным;
- первый hero screenshot был сделан до завершения media settle и исключён из нормализованных evidence;
- stack выводился по runtime, а не по исходному репозиторию.
