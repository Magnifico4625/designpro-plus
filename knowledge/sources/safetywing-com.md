# SafetyWing — compact evidence note

- Source ID: `safetywing-com`
- URL: https://safetywing.com/
- Captured: 2026-07-22
- Reviewed: 2026-07-22
- Full report SHA-256: `cb3a80ad0de3e6e5733053e312b920da021400289fde116c8060bd2c6aa1b191`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

SafetyWing заслуживает включения как сильный пример страхового продукта, в котором авторская иллюстрация не заменяет принятие решения. План, возраст, дополнительные опции, цена, cadence и conversion state образуют один интерактивный workbench; coverage, exclusions и policy остаются частью основной истории, а не только footer-юридикой.

Направление нельзя переносить как «яркий travel-landing». Его ценность — в связке category-native вопросов, реального расчёта и governed conditions. Наблюдаются значимые риски: observed reduced-motion не отключает активную CSS-анимацию, 17 кнопок не имеют осмысленного имени, а обещания о скорости reimbursement/support не имеют рядом видимого scope.

## 10. Сильные решения

1. **Audience gateway — часть композиции.** Общий travel scene делает разные routes родственной системой.
2. **Pricing workbench — proof, не декор.** Возраст 18–39 -> 40–49 меняет Essential `$62.72 / 4 weeks` на `$102.76 / 4 weeks`; Complete меняет taxonomy/options/commitment и показывает `$253.50 monthly` для 40–49.
3. **State остаётся рядом с действием.** Price, cadence и commitment не спрятаны за удалённой submit-кнопкой.
4. **Compliance встроен в journey.** Возрастные/валютные qualifiers, limits/exclusions, full policy и administrator/underwriter relationship доступны в product architecture.
5. **Illustration system category-native.** Airport/travel scenes дают эмоциональный carrier, но не скрывают plan and coverage controls.
6. **Образцовый alt coverage для rich illustration.** 53 из 55 images имеют non-empty alt, включая конкретные описания сцен.

## 11. Слабые решения и риски

1. Observed reduced-motion не подавляет 1-second bounce и не уменьшает число active motion states.
2. Семнадцать unnamed/generic animation buttons ухудшают accessible-name quality.
3. `within a few days` и `in less than a minute` не показывают рядом period, denominator, start point или method. Discoverable first-party Complete policy указывает 15 business days после complete information; это не доказывает универсального юридического противоречия для всех планов, но блокирует использование marketing phrase как самостоятельной trust metric.
4. Testimonials имеют имена и портреты, но в inspected surface нет даты, policy/product context, verification method или permission record.
5. На длинном маршруте несколько H1 (`Global...`, `Explore what's covered`) и persistent layers требуют zoom/focus review.
6. Global selected plan обновляет множество `Get covered now` links; Essential card может сохранять label Essential при CTA, наследующем destination Complete. Это coherence risk, не подтверждённый purchase-flow defect.

## 14. Reusable patterns

- **Decision-linked pricing workbench (candidate):** управляемые inputs обновляют price, cadence, commitment и conversion state в одном читаемом surface.
- **Dual-audience editorial gateway:** разные product roles получают самостоятельные routes, пока общая visual world сохраняет принадлежность одному бренду.
- **Compliance-as-product chapter:** limits, eligibility, exclusions и policy link присутствуют именно там, где посетитель принимает решение.
- **Illustrated category world:** оригинальная scene делает travel/coverage context понятным, не заменяя product evidence.

## 15. Не копировать

Нельзя переносить SafetyWing name/logo, travel characters, airport scenes, exact palette/illustration system, copy, pricing, coverage limits, country/US restrictions, policy/legal text, underwriter identity, testimonials, claim/support performance claims или purchase URLs. Используются только абстрактные композиционные, evidence и interaction principles.

## 16. Уроки для будущего плагина DesignPro+

- Для configurable regulated product выбирать visual direction после inventory inputs, governed conditions и proof assets; иллюстрация — carrier, не доказательство.
- Pricing state, shown price/conditions и CTA destination должны проверяться как единая state machine до публикации.
- Trust-heavy route может использовать иллюстрацию и warmth, только если coverage/eligibility/policy остаются в основном journey.
- Любая точная speed claim требует visible scope; policy text не должен молча «спасать» headline.
- Motion audit обязан проверять фактическое reduced-motion runtime behavior, а не наличие CSS rule.
- Rich illustration может быть сильным evidence carrier только при semantic alt/crop/context governance.
- В DesignPro+ implementation profile для такого направления приоритетны React/CSS state management, legal content model, responsive QA и accessible controls, а не motion library.

## 17. Источники и ограничения

First-party routes, captured 2026-07-22:

- https://safetywing.com/
- https://safetywing.com/nomad-insurance
- https://safetywing.com/nomad-insurance/policy
- https://safetywing.com/privacy-policy

Дополнительно проверен discoverable first-party Complete policy material для контекста 15-business-day wording. Не выполнялись signup, purchase, claim, chat/contact, payment, form validation, screen-reader session, 200% zoom, full keyboard traversal, performance trace и network-level consent audit. Параметры, не зафиксированные в evidence, не следует считать измеренными.
