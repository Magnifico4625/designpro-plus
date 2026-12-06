# Slush — compact evidence note

- Source ID: `slush-app`
- URL: https://slush.app/
- Captured: 2026-07-16
- Reviewed: 2026-07-16
- Full report SHA-256: `d6da0514e6421f48783ae5b85cd9f8e9b3e6b0f4a256c07a70e8f76116f9e46a`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Slush достоин библиотеки как сильный пример **playful crypto brutalism**. Он отказывается от темного «хакерского терминала» и делает self-custody wallet похожим на энергичный журнал и дружелюбную игрушку: огромная condensed type, мягкая синяя 3D-труба, комиксные монеты и кошельки, яркие poster cards и реальные product states.

Главный урок — не копировать яркость, а управлять контрастом между эмоциональным снижением страха и серьезным доказательством контроля. Визуальная система сильна; mobile navigation и semantic duplication заметно слабее и не должны переходить в DesignPro+.

## 10. Сильные решения

- **Playful risk reframing:** категория становится менее пугающей без отказа от product screenshots.
- **Poster-card ecosystem:** одна card grammar принимает DeFi, audience, support и social-proof content.
- **Controlled palette plurality:** много цветов, но у всех одинаковая outline/material logic.
- **Interface-first task proof:** earn/swap/stake/explore показаны через реальные wallet states.
- **Multi-surface switcher:** Mobile/Web/Extension сравниваются в одном стабильном proof slot.
- **Reduced-motion support:** сложный motion stack имеет проверенный статический режим.
- **Audience-by-fluency:** newcomers, power users и developers получают разные маршруты.

## 11. Слабые решения и риски

- Fixed mobile navigation перекрывает content почти на каждой главе.
- Plus/menu button не имеет имени, `aria-expanded` и проверяемого compact state.
- Announcement link содержит фразу о waitlist 30 раз в accessibility tree.
- GET SLUSH marquee создает около 30 полноценных focusable links без inert/hidden treatment.
- Carousel bullets не имеют accessible names.
- Product tabs не сообщают selected/controlled state.
- “Join the millions” и “Trusted by millions” не имеют count source или period.
- Testimonials не дают direct source/permission route.
- “Vetted ways” не сопровождается homepage-критериями отбора; guide/FAQ существуют глубже.
- Security route использует широкие claims без видимых audit/technical evidence links в захваченном тексте.
- 23 scripts и широкий motion stack повышают regression/maintenance cost.

## 14. Reusable patterns

- `playful-risk-reframing` — friendly material и illustration снижают страх, но risk/control proof остается явным.
- `poster-card-ecosystem` — condensed headline, outlined module и semantic color создают масштабируемую campaign grammar.
- `multi-surface-product-switcher` — один proof slot сравнивает mobile/web/extension.
- `campaign-module-protocol` — яркие главы остаются частью одного design system.
- `audience-by-role-grid` получает вариант segmentation by fluency: newcomer / power user / developer.

## 15. Не копировать

Нельзя переносить логотип Slush, синюю трубчатую форму, монеты, ракету, кошелек, персонажей, конкретные poster compositions, Sui/protocol logos, screenshots, testimonials, тексты и Lateral-based lockups. Переносимы только абстрактные отношения: friendly-vs-proof balance, outlined card grammar, poster/body type roles и multi-surface comparison.

## 16. Уроки для будущего плагина DesignPro+

1. Для intimidating category разрешать playful direction только после inventory реального risk/control proof.
2. Разделять emotional hero и interface proof, но располагать доказательство сразу после обещания.
3. Давать ярким campaign modules общий contract: outline, radius, type roles, CTA и responsive order.
4. На mobile считать высоту persistent navigation как долю viewport; default/resting state должен быть compact.
5. Любые visual marquee clones исключать из accessibility tree и tab order.
6. Tabs требуют `role=tab`, `aria-selected`, `aria-controls`, keyboard state и focus retention.
7. Scale claims и testimonials не становятся доказательством из-за громкой poster type.
8. В high-stakes продукте “vetted”, “secure” и “fraud prevention” требуют отдельного evidence route и методологии.
9. Проверенный reduced-motion может позволить выразительный GSAP stack, но не оправдывает лишние plugins.
10. Originality, coherence, proof completeness и accessibility оцениваются четырьмя независимыми scores.

## 17. Источники и ограничения

Проверены public homepage, `/security`, `/defi`, desktop/mobile screenshots, DOM/computed styles, tabs, fixed navigation, semantic repeats, runtime scripts и emulated reduced motion. Сырые данные находятся в `.cloner-worktrees/slush-app/docs/research/slush.app/`, доказательные изображения — в `reference-library/sites/slush-app/evidence/screenshots/`.

Исследование не подтверждает безопасность кошелька, надежность протоколов, доходность DeFi, custody implementation, аудит smart contracts, происхождение testimonials или точное число пользователей. Security screenshot не сохранился из-за timeout, но текст маршрута зафиксирован. Авторские assets используются только как evidence и не предназначены для будущих генераций DesignPro+.
