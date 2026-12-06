# Feather Insurance — compact evidence note

- Source ID: `feather-insurance-com`
- URL: https://feather-insurance.com/
- Captured: 2026-07-23
- Reviewed: 2026-07-23
- Full report SHA-256: `3a19756da1939fbeb37aff87b4307e2dc05a1faba9daae4f2b0b32505b40af40`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Feather заслуживает включения в библиотеку как сильный пример trust-led страховой истории, где спокойная фотографическая подача поддерживается реальными category-native механизмами: продуктовой таксономией, маршрутом рекомендации, публичной ценой, явными исключениями, отзывами с внешними источниками и доступной legal identity.

Главная ценность не в кремовой палитре или lifestyle-фотографии, а в последовательном накоплении доверия. При этом evidence не позволяет считать калькулятор подтвержденным decision-linked workbench: изменение состояния и согласованность CTA не удалось проверить. Также обнаружены существенные разрывы между публичным accessibility-намерением и наблюдаемым поведением, а точные маркетинговые метрики не имеют достаточного scope.

## 10. Сильные решения

1. **Trust ladder имеет разные типы доказательств.** Обещание последовательно поддерживают каталог, recommendation route, companion proof, внешние reviews, content, EU/GDPR layer и юридическая идентичность.
2. **Страховая таксономия опережает стиль.** Health/Basics/Life, coverage, exclusions, calculator и intermediary status помогают принять решение сильнее, чем сама визуальная оболочка.
3. **Exclusions являются first-class content.** Broken glass, own property, locksmith service и fines/penalties перечислены до следующего conversion chapter.
4. **Price и family inputs собраны в одном surface.** Даже без подтверждённого state change панель показывает понятную модель будущего decision support.
5. **Social proof имеет discoverable sources.** Google Maps и Trustpilot доступны как внешние destinations; видимы aggregate claims и именованные отзывы.
6. **Legal identity доступна.** Imprint раскрывает Popsure Deutschland GmbH, register details, managing director, IHK membership и лицензию посредника по § 34d Abs. 1 GewO.
7. **Photography имеет semantic coverage.** Все 52 изображения desktop homepage имели `alt`, включая описательные alt для hero, companion, app и product imagery.

## 11. Слабые решения и риски

1. Reduced-motion preference не подавляет наблюдаемые appear-in animations.
2. Публичная accessibility page заявляет стремление к EAA и WCAG 2.1 AA, но не сообщает tested templates, дату, метод и known exceptions.
3. На desktop homepage не обнаружены `main` и `footer` landmarks, хотя соответствующий контент визуально присутствует.
4. Две кнопки не имеют текста, `aria-label` или title.
5. Accessible labels социальных ссылок перепутаны: Facebook ведёт в Instagram, Instagram - в Facebook.
6. Claims `84%`, `95,000 happy customers`, `22,000+ claims processed`, `4.8 Star rating`, `Over 1,700 reviews` и `in days, not months` не показывают рядом период, denominator/method или start point.
7. Review proof не показал permission records, даты и достаточный product context.
8. Продуктовый маршрут длиной около 11 393 px даёт прямой путь к pricing, но оставляет coverage, proof и FAQ в линейном потоке без локального wayfinding.
9. Calculator state change и CTA persistence не подтверждены и не могут использоваться как положительное evidence.

## 14. Reusable patterns

- **Trust ladder (candidate evidence):** разные типы доказательств последовательно уменьшают неопределённость от proposition до legal identity.
- **Compliance as structural layer (candidate evidence):** coverage, exclusions, terms, privacy и intermediary status встроены в продуктовую историю.
- **Coverage-family product taxonomy:** каталог группирует полисы по страховой задаче, помогая сравнивать соседние потребности без искусственной audience segmentation.
- **Bounded family-price panel:** inputs, текущая цена и CTA находятся рядом; переносим только композиционный принцип, пока state transition не подтверждён.
- **Recommendation gateway as routed question:** обещание помочь отказаться от ненужного продукта может укреплять доверие, но требует отдельной проверки assessment logic и результата.

## 15. Не копировать

Нельзя переносить Feather name/logo, фотографии, тексты, exact palette, product taxonomy labels как готовую IA, цены, coverage amounts, exclusions, customer/claims counts, ratings, testimonials, recommendation copy, legal text, licensing identity, app assets или conversion destinations.

Переносимы только абстрактные принципы: trust sequencing, category-native decision support, явные exclusions, близость price/inputs/CTA и включение legal ownership в content architecture.

## 16. Уроки для будущего плагина DesignPro+

- Для regulated product сначала инвентаризировать category signals, legal conditions и proof assets, затем выбирать photographic/editorial direction.
- Explicit exclusions перед conversion являются сильным trust mechanism и не должны быть спрятаны в footer.
- Наличие inputs, price и CTA в одной панели ещё не доказывает configurator: coherence audit должен проверить реальное изменение состояния, цену и destination.
- Recommendation gateway нельзя считать decision engine, пока не проверены вопросы, output, qualifications и отказ от нерелевантного продукта.
- Точные проценты, counts, ratings и turnaround claims требуют видимого периода, denominator, method, start point и source.
- Accessibility claim требует behavioral evidence: landmarks, names, focus, zoom, keyboard и reduced-motion должны проверяться независимо от декларации.
- Длинный mobile route обязан иметь wayfinding не только к pricing, но и к coverage, exclusions, proof и FAQ.
- Image-led trust direction требует alt/crop governance и подтверждения ownership/license, а не только красивой фотографии.
- Implementation profile должен приоритизировать semantic structure, legal content model, consent, state verification и responsive QA перед декоративным motion.

## 17. Источники и ограничения

First-party routes, captured 2026-07-23:

- https://feather-insurance.com/
- https://feather-insurance.com/personal-liability-insurance
- https://feather-insurance.com/accessibility
- https://feather-insurance.com/privacy-policy
- https://feather-insurance.com/impressum
- https://feather-insurance.com/terms-and-conditions
- связанный first-party licensing PDF 2026 года.

Evidence основано на desktop 1440x900, product desktop 1280x720 и 1440x900, mobile 390x844, browser audit и legal summaries из research workspace. Не выполнялись signup, recommendation assessment, quote completion, purchase, claim, account, support, отправка форм или ввод персональных данных. Не проводились screen-reader session, 200% zoom, полный keyboard traversal, performance trace, network consent trace и cross-browser audit.

Связанные full-page screenshots повреждены повторяющимися/stitched секциями и не являются надёжным evidence. Calculator state change и CTA persistence не подтверждены. Risk-carrier policy PDFs, кроме доступных licensing/terms routes, не проверялись.
