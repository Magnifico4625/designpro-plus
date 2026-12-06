# Raven Health — compact evidence note

- Source ID: `ravenhealth-com`
- URL: https://ravenhealth.com/
- Captured: 2026-07-17
- Reviewed: 2026-07-17
- Full report SHA-256: `ccf24ef78cfa79b0bbe95ca9204ed181e003c6d76f0d1ace62b725b3e8e3c665`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Raven Health заслуживает включения как сильный пример **interface-led vertical SaaS для регулируемой ниши**. Сайт не пытается выиграть только эффектным hero. Он последовательно показывает продукт в знакомых ABA-задачах, затем добавляет клиентов, billing outcomes, security language, именованные отзывы, кейсы, прозрачную цену и доступный календарь демо.

Его главная ценность для DesignPro+ — workflow-to-proof architecture: клиническая работа, операции и revenue cycle сведены в одну историю. Однако доказательность неоднородна. Реальные UI, цены и именованные клиенты сильны; “hundreds of clinics”, `98%+`, восемь дней и `<1%` не раскрывают период и методику. В accessibility также есть серьезный разрыв между аккуратным визуалом и семантикой меню, вкладок и непрерывной анимации.

## 10. Сильные решения

1. **Вертикальный продукт узнается без логотипа.** ABA, BCBA/RBT, session notes, authorizations, credentialing, claims и clinical reporting встроены в структуру.
2. **Реальные UI являются главным media asset.** Они показывают mechanism, а не только создают атмосферу.
3. **Клиническая и финансовая истории соединены.** Это отражает реальную практику, а не каталог разрозненных features.
4. **Pricing достаточно прозрачен.** Видны `$29/client/month`, annual commitment, implementation fee, 5% of paid claims и credentialing fees.
5. **Demo route не является тупиком.** Calendly показывает доступные даты; рядом есть телефон sales.
6. **Social proof attributable.** Testimonial и cases привязаны к людям и организациям.
7. **FAQ семантически прост.** Native disclosure лучше кастомного div-accordion.
8. **Mobile сохраняет product proof.** Пользователь получает тот же механизм решения, а не обедненный promise-only экран.

## 11. Слабые решения и риски

1. **Outcome metrics не имеют governance metadata.** Нет периода, denominator, cohort, owner и methodology.
2. **Scale claim не ограничен.** “Hundreds of clinics” нельзя независимо пересмотреть.
3. **HIPAA label сильнее публичного evidence.** Видны first-party claims об encryption и safeguards, но нет внешнего certification/audit route.
4. **Непрерывный GIF нельзя остановить.**
5. **Reduced-motion почти отсутствует.**
6. **Product tabs визуальны, но не семантичны.**
7. **Mobile menu trigger недоступен с клавиатуры и screen reader.**
8. **Logo data quality слабее визуального слоя.** Часть alt text повторяется для разных клиентов, встречаются пустые labels и неаккуратные href.
9. **Mobile story слишком длинный без wayfinding.**
10. **“Now FREE!” не имеет expiry/review date.**
11. **Legacy runtime тяжел.** WordPress/Divi, несколько motion libraries, form/booking и множество analytics/marketing scripts увеличивают performance, privacy и maintenance surface.

## 14. Reusable patterns

### Trust ladder for regulated vertical SaaS

Category fit → interface mechanism → customer context → operational outcomes → workflow breadth → compliance safeguards → attributable cases → pricing/demo → objections.

### Workflow-to-proof map

Каждая клиническая, административная, финансовая и compliance-задача получает собственный proof carrier: interface state, governed document, case, limitation или проверяемый route.

### Case-study evidence stack

Client identity → practice context → challenge → product/service intervention → operational results → attributable quote. Metrics учитываются только после methodology audit.

### Paired clinical and revenue narrative

Clinical delivery и revenue cycle показываются как одна operating system, потому что решение о покупке зависит от обеих сторон практики.

## 15. Не копировать

- бренд Raven Health и raven imagery;
- тексты и claims;
- product UI, animated GIF и device composition;
- customer logos, testimonials и case copy;
- конкретные metrics;
- фотографии и brand video;
- exact pricing;
- violet palette как замену собственной системе;
- HIPAA wording без собственного legal/compliance review.

Переносимы только абстрактные proof structures, semantic rules и category reasoning.

## 16. Уроки для будущего плагина DesignPro+

1. **Regulated vertical SaaS начинается с workflow-to-proof map.** Агент должен перечислить клинические, административные, revenue и risk workflows и назначить каждому evidence carrier.
2. **Soft visual language не снижает evidence bar.** Дружелюбие помогает входу, но claims о compliance, billing и clinical outcomes требуют governance.
3. **Interface proof должен быть безопасным и решающим.** Проверяются permission, отсутствие patient data, legibility, state purpose и связь с buyer question.
4. **Metrics хранят entity, period, denominator, methodology, source owner и reviewed date.**
5. **Compliance label не равен assurance.** Нужны safeguards, scope, responsibility boundary, legal route и, где применимо, независимое evidence.
6. **Product switcher проходит semantic contract audit.** Active CSS class не считается выбранным состоянием.
7. **Animated screenshots считаются autoplay media.** GIF требует static alternative или pauseable format.
8. **Pricing и promotions являются governed content.** У бесплатного или временного предложения должны быть eligibility, expiry и owner.
9. **Mobile evidence density требует wayfinding budget.** Сохранение всех desktop proofs полезно, но после определенной длины нужны anchors, shortcuts или progressive disclosure.
10. **Технологический профиль выбирается заново.** Нельзя копировать legacy WordPress/Divi/plugin stack, если поведение достигается меньшей системой.
11. **Design score разделяется на coherence, evidence, accessibility, performance и originality.** У Raven сильные coherence/evidence architecture, но заметные accessibility и claim-governance gaps.

## 17. Источники и ограничения

Источники:

- https://ravenhealth.com/
- https://ravenhealth.com/pricing/
- https://ravenhealth.com/schedule-demo/
- https://ravenhealth.com/case-studies/crescent-bloom/
- live DOM и accessibility snapshots;
- computed styles, scripts/styles inventory и CSS media-rule inspection;
- desktop/mobile screenshots captured 2026-07-17.

Ограничения:

- формы и booking не отправлялись;
- patient data или авторизованные product states не исследовались;
- HIPAA/compliance claims не проходили независимую юридическую проверку;
- metrics проверены на внутреннюю связность, но не подтверждены аналитическими источниками;
- desktop hover states и все marketing overlays не проходили exhaustive testing;
- live content и Calendly availability могут измениться после даты захвата.
