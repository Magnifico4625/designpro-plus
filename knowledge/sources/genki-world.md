# Genki — compact evidence note

- Source ID: `genki-world`
- URL: https://genki.world/
- Captured: 2026-07-23
- Reviewed: 2026-07-23
- Full report SHA-256: `f2671f34ec88d428cecd9ab45a2ed4ccc2244a35f103a0b1e8c6fe10d8623215`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Genki заслуживает включения в библиотеку как сильный пример friendly illustrated insurance journey, где дружелюбный визуальный слой подчинён реальным category-native сигналам: сравнению двух страховых моделей, сценарию оплаты лечения, паритету coverage/exclusions, ограничениям, обязанностям, квалифицированным ценам, документам и регулируемой идентичности.

Главная переносимая ценность — не иллюстративный стиль, а архитектура доверия и равный вес обещаний и ограничений. Одновременно сайт показывает серьёзные governance-риски: `75,000+` против `60,000+`, `4.1/885` против `4.2/930` и `Paid within 2 weeks` против `just 3 business days` без достаточного scope. Quote-state и его сохранение до conversion не проверены.

## 10. Сильные решения

1. **Coverage и exclusions имеют равный визуальный вес.** Пользователь видит не только обещание, но и ограничения, geography, obligations и waiting periods.
2. **Разные proof layers уменьшают разные виды неопределённости.** Scenarios, payment process, comparison, documents, insurer/intermediary identity, registration и legal routes полезны, но не образуют подтверждённый central `trust-ladder`: claim-to-evidence map и CTA placement не проверены, а aggregate review proof противоречив.
3. **Две process lanes делают claim mechanics понятными.** Небольшой doctor visit требует user payment и claim form; hospital stay использует emergency hotline и direct insurer payment.
4. **Product comparison различает реальные jobs.** Native и Traveler не изображены как декоративные тарифы одного продукта.
5. **Квалификаторы находятся рядом с решениями.** Prices Native объяснены как примеры для 30-летнего человека без deductible; product cards предупреждают о limits и approvals.
6. **Governed documents — first-class destinations.** Product Information и Insurance Conditions доступны из product route вместе с insurer/agent identity.
7. **Carousel controls имеют имена и наблюдаемое pointer-state.** Direction, disabled state и движение rail подтверждены кликом; keyboard, focus и slide announcement остаются непроверенными.
8. **First-party privacy route описывает insurance workflow.** Указаны controller, DPO, processors, sensitive insurance/health uses и retention categories, но полный data-entry flow и соответствие реальных полей consent/purpose не проверены.

## 11. Слабые решения и риски

1. About показывает `75,000+ Nomads`, а consultation — `60,000+ travelers`; period, definition и methodology отсутствуют.
2. First-party reviews показывают `4.1/5` и `885`, а consultation widget — `4.2/5` и `930` в тот же capture.
3. Homepage обещает doctor-visit claim `Paid within 2 weeks`, Native — reimbursement `just 3 business days`; start event, denominator, percentile и payment boundary не определены.
4. Review page содержит именованного reviewer и context, но не показывает достаточную date/product normalization; alt `rating missing` ухудшает semantics.
5. Traveler и Native слишком длинны для mobile без local wayfinding.
6. Closed mobile menu text остаётся в accessibility tree; overlay не использует `aria-hidden` или `inert`.
7. `html[lang]` на homepage пуст.
8. Native hero использует H2 вместо H1.
9. Benefit scroller не имеет собственного role/name/tabindex.
10. Quote journey не завершался, поэтому recommendation logic, price state, review/correction и persistence до purchase неизвестны.
11. Privacy heading numbering дублирует `§15`, а последующие ссылки используют §18/§19; это document-maintenance risk, не юридическое заключение.

## 14. Reusable patterns

- **Proof layering with an incomplete trust map:** scenarios, process, product comparison, documents и legal identity поддерживают разные этапы решения, но central `trust-ladder` остаётся `insufficient_evidence` без scoped claim map и CTA-placement audit.
- **Coverage/condition architecture with unknown legal owner:** insured, not insured, restrictions, obligations и document destinations являются основными главами, но central `compliance-as-structural-layer` остаётся `insufficient_evidence` до проверки owner/issuer, содержимого документов и mobile relationship.
- **Coverage-exclusion parity layout:** использовать как вариант compliance pattern, а не автоматически создавать новый центральный паттерн.
- **Parallel care-payment lanes:** различать reimbursement flow и direct-payment emergency flow через сценарии.
- **Qualified example pricing:** помещать profile assumptions и plan limits непосредственно рядом с monthly price.
- **Named pointer-tested rail controls:** previous/next buttons меняют rail и disabled state; keyboard operation, focus visibility/retention, slide announcement и semantics самого scroller не проверены.

## 15. Не копировать

Нельзя переносить Genki name/logo, SVG-иллюстрации, тексты, exact palette, product names Native/Traveler, coverage amounts, deductibles, ages, prices, exclusions, waiting periods, testimonials, customer/review counts, Trustpilot representation, insurer/intermediary identity, legal wording, registration data или consultation flow.

Переносимы абстрактные принципы: равный вес покрытия и исключений, scenario-based process explanation, разделение product jobs, близость price qualifications и first-class governed documents.

## 16. Уроки для будущего плагина DesignPro+

- Для страхового сайта сначала строить evidence map из product jobs, coverage, exclusions, restrictions, obligations, price qualifiers, documents и regulated identity; затем выбирать visual language.
- Friendly illustration является оболочкой, а не доказательством качества продукта.
- Coverage-exclusion parity следует предлагать как вариант `compliance-as-structural-layer`, когда обе стороны можно поддерживать актуальными.
- Aggregate counts, ratings и time promises должны иметь единого владельца, дату/период, определение, denominator и source.
- Recommendation entry нельзя считать decision-linked workbench, пока не проверены input state, eligibility, price, review/correction и conversion handoff.
- Длинный mobile insurance route требует anchored wayfinding к coverage, exclusions, restrictions, price и documents.
- Closed overlay должен быть действительно inert и отсутствовать в accessibility tree; CSS translation и `pointer-events:none` недостаточны.
- Carousel audit должен проверять не только button names, но и scroller role/name, focus access, direction и disabled-state transition.
- Coherence audit должен ловить пустой `html[lang]`, H2 вместо route H1 и неуправляемую document numbering.
- Visual, evidence, accessibility и implementation-cost scores должны оцениваться отдельно.

## 17. Источники и ограничения

First-party routes, captured 2026-07-23:

- https://genki.world/
- https://genki.world/products
- https://genki.world/products/traveler
- https://genki.world/products/native
- https://consultation.genki.world/v2
- https://genki.world/about
- https://genki.world/reviews
- https://genki.world/privacy-policy
- https://genki.world/terms-of-service
- https://genki.world/agent-information
- https://genki.world/legal-notice
- public Product Information и Insurance Conditions destinations.

Evidence основано на desktop 1440x900, mobile 390x844, `evidence/browser-audit.json`, `evidence/legal-page-summaries.json` и сохранённых sectional screenshots. Не выполнялись signup, завершение recommendation, quote, purchase, claim, support, account, form submission или ввод персональных данных. Не проводились screen-reader session, 200% zoom, полный keyboard traversal, performance trace, consent-network trace или cross-browser audit.

Product documents не проверялись глубже публичных HTML/link destinations; юридическое заключение не давалось. Browser session мог содержать существующее consent state. Trustpilot values не аудировались как business performance. Права, лицензирование и production pipeline SVG-иллюстраций не установлены.
