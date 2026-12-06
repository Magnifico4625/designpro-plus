# Pally — compact evidence note

- Source ID: `pally-com`
- URL: https://www.pally.com/
- Captured: 2026-07-16
- Reviewed: 2026-07-16
- Full report SHA-256: `ecb2058105e8960688938d44914a442d1eac6aa72d2c7247caffda5a8205e4b5`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Pally заслуживает включения как сильный пример **метафоры, выведенной из архитектуры продукта**. Тонкие линии означают разрозненные контексты, сходятся в одну синюю нить и буквально входят в iMessage. Это делает стандартную SaaS-последовательность индивидуальной.

## 10. Сильные решения

1. Одна метафора связывает все главы.
2. Before-state показан реальными фрагментами контекста, а не общим claim.
3. Sticky conversation демонстрирует продукт в знакомой среде iMessage.
4. Use cases сформулированы как request → response → connected apps.
5. Цена названа уровнем делегирования: знакомство, вся жизнь, замена executive assistant.
6. Reduced-motion сохраняет сообщение и повышает мгновенную читаемость.

## 11. Слабые решения и риски

- FAQ-триггеры представлены generic elements, а не доступными buttons с `aria-expanded`.
- Mobile не предлагает навигацию по длинной странице.
- 31 из 66 `img` не имеют alt; большая часть — декоративные app icons, но классификация не обозначена явно.
- Testimonials имеют имена и портреты, однако их реальность и разрешения не подтверждаются homepage.
- Счётчик `0 things handled this week` в момент захвата может ослаблять proof.
- $200 tier делает сильное обещание реального ассистента и требует особенно убедительного operational evidence.

## 14. Reusable patterns

- Distributed-context convergence.
- Sticky conversation demonstration.
- Dialogue use-case card.
- Integration orbit around an orchestrator.
- Delegation-depth pricing.
- One semantic line across chapters.

## 15. Не копировать

Логотип, номера телефонов, тексты, testimonials, портреты, iPhone/iMessage композицию, app marks и точную синюю thread-сценографию. Переносим только принцип превращения product flow в собственную метафору.

## 16. Уроки для будущего плагина DesignPro+

1. Искать визуальную метафору внутри движения данных продукта.
2. Для AI agent показывать user intent, requested permission и completed action.
3. Считать sticky demo доказательством только при реалистичных состояниях.
4. Проверять autonomy claims и integration depth, а не доверять логотипам.
5. При high-motion направлении обязательна эквивалентная static story.
6. Проверять mobile wayfinding на страницах длиннее 10 000 px.
7. Pricing может выражать depth of delegation вместо количества функций.
8. Testimonials без independently verifiable context не повышают confidence.

## 17. Источники и ограничения

Живая homepage, DOM/accessibility snapshots, computed styles, asset inventory, desktop/mobile screenshots и эмуляция reduced motion. Подтверждены SMS CTA `sms:+12132856642`, Next.js chunks, 30 resource images, 60 inline SVG, 3 fonts, отсутствие canvas/video и наличие reduced-motion CSS. Не проверялись реальный сервис, подписка, безопасность integrations, достоверность testimonials и права на портреты.
