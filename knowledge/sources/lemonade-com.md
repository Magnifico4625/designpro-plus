# Lemonade Netherlands (English) — compact evidence note

- Source ID: `lemonade-com`
- URL: https://www.lemonade.com/nl/en
- Captured: 2026-07-20
- Reviewed: 2026-07-20
- Full report SHA-256: `7490472b8067505d398841cc93efbe6a4d97a88082389e92919f7af519bdb0d0`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Lemonade заслуживает включения как сильный пример **playful risk reframing** и многоступенчатой trust-архитектуры. Сайт делает сложную страховую услугу визуально легкой: почти монохромная линейная иллюстрация, редакционная serif-типографика, разговорный тон и один сигнальный pink. Это не просто «милый fintech»: домашние предметы, смартфон, claims-сценарий и юридическая инфраструктура последовательно переводят абстрактную страховку в понятные действия.

Главное ограничение — дружелюбие местами опережает доказательность. Метрики `3sec`, `+4.9` и `~40%` визуально доминируют, но рядом нет периода, знаменателя и методологии. На mobile непрерывная лента не имеет reduced-motion, меню не закрывается Escape и не управляет фокусом, а sticky CTA перекрывает текст. Поэтому направление ценно как дизайнерская система, но его нельзя переносить без отдельного evidence/accessibility слоя.

## 10. Сильные решения

1. **Один акцент имеет семантику.** Pink последовательно означает действие, подтверждение, цифровой шаг или движение выплаты.
2. **Category fear переведен в домашние объекты.** Вместо абстрактных щитов и замков показаны реальные вещи и ситуации, которые страхует продукт.
3. **Trust накапливается слоями.** Цена -> rating/reviews -> механизм -> claims -> business model -> публичная компания/рейтинг/регуляторы.
4. **Claims flow показывает две ветки.** `If instantly approved` не скрывает human team для более сложных случаев.
5. **Policy 2.0 является proof-asset.** Пример не прячется в PDF и визуально отмечен как `SAMPLE POLICY`.
6. **Visual system экономичен.** Уникальность достигается собственными иллюстрациями и role-based accent, а не тяжелым эффектным стеком.

## 11. Слабые решения и риски

1. `3sec`, `+4.9`, `~40%` и homepage `4.9` не сопровождаются на видимом экране периодом, знаменателем и методологией.
2. Global reviews могут смешивать рынки/продукты; часть reviewers могла получать компенсацию. Это нельзя выдавать за независимое доказательство именно NL-продукта.
3. FAQ содержит конфликт: продукт Buildings предлагается на homepage, но один contents-фрагмент говорит о buildings insurance, «which we don't currently offer». Это признак устаревшего или межрыночного контента.
4. Giveback зависит от капитала и регуляторных требований и не является гарантированной выплатой, хотя homepage storytelling может считываться увереннее.
5. Accessibility statement заявляет WCAG 2.2 AA, но live-проверка нашла отсутствие reduced-motion, слабую keyboard/focus-модель menu и перекрытие контента sticky CTA.
6. `from` prices индивидуализируются и не должны подаваться как типичный premium без видимого scope.
7. Длинная mobile-страница не дает section wayfinding, кроме menu и sticky conversion.

## 14. Reusable patterns

- **Playful risk reframing:** дружелюбная иллюстрация и язык снижают страх, но risk/control/evidence остаются прямыми.
- **Pink event semantics:** один акцент размечает действие, подтверждение и результат.
- **Trust ladder:** разные proof-типы распределяются по journey, а не сваливаются в один logo wall.
- **Plain-language policy specimen:** явно маркированный sample объясняет who/when/what/where/how much и ведет к актуальным условиям.
- **Conditional automation handoff:** fast path и human-review path показываются в одном flow.
- **Compliance as structural layer:** entity, regulator, complaints, privacy и terms являются частью product architecture.

## 15. Не копировать

Нельзя переносить logo/wordmark, фирменный pink как идентичную бренд-связку, линейные иллюстрации и персонажей, testimonial copy/avatars, fictitious policy person/address, pricing, claims metrics, Giveback-механику, regulator/license identifiers и юридические тексты. Переиспользуются только абстрактные роли, последовательность доказательств и правила доступности.

## 16. Уроки для DesignPro+

- Для high-consequence продукта сначала строить claim-to-evidence map, затем выбирать playful visual language.
- Акцентный цвет должен иметь системную роль, а не просто повышать «вау».
- Любая точная speed/rating/approval metric требует period, denominator, source и methodology рядом с proof.
- AI/automation story обязан показать условие instant path и точку human review.
- Accessibility claim нельзя повышать до evidence без behavioral test; меню, overlays, motion и sticky layers проверяются отдельно.
- Mobile persistent CTA должен иметь зарезервированное место и не перекрывать чтение.
- Cross-market testimonials и FAQ требуют scope/freshness audit; локализованный shell не гарантирует локализованное evidence.
- Sample policy является сильным proof-asset только при явной маркировке и ссылке на действующие условия.

## 17. Источники и ограничения

First-party routes, проверенные 2026-07-20:

- https://www.lemonade.com/nl/en
- https://www.lemonade.com/nl/en/claims
- https://www.lemonade.com/nl/en/giveback
- https://www.lemonade.com/nl/en/policy-two
- https://www.lemonade.com/nl/en/faq
- https://www.lemonade.com/nl/en/terms-of-service
- https://www.lemonade.com/nl/en/legal-stuff
- https://www.lemonade.com/nl/en/privacy-policy
- https://www.lemonade.com/nl/en/accessibility

Evidence/screenshots фиксируют только публичные состояния без авторизации и отправки quote/claim. Chat quote, account, payment, claims submission, network-level consent classification и assistive-technology screen-reader session не запускались. Значения контейнеров/spacing, не доступные напрямую, помечены inferred. Полные asset bundles и proprietary fonts не сохранялись.
