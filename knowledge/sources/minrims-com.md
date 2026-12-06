# Minrims — compact evidence note

- Source ID: `minrims-com`
- URL: https://minrims.com/
- Captured: 2026-07-23
- Reviewed: 2026-07-23
- Full report SHA-256: `e6fe992e8a8126e1150a3030462f15fa87591afe24879e061459327bbda29a17`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Minrims заслуживает включения в библиотеку как сильный, но проблемный пример того, как один физический объект может нести почти всю визуальную систему и последовательно объяснять продукт через hero, чертежи, folding-сцену, feature-мозаику и полноэкранные use cases.

Главная ценность референса — не светлая минималистичная стилистика сама по себе, а точное совпадение category signal и proof asset: форма очков, шарниры, круглый кейс, MagSafe и iPhone показывают, что продаётся и почему это отличается от обычных readers. При этом сайт нельзя считать образцом доступности или governance: fixed header перекрывает заголовки и изображения, meaningful product images имеют пустой `alt`, character-splitting дробит текст в accessibility snapshot, reduced-motion не предотвращает scroll-triggered reveal, а patent-формулировки расходятся.

## 10. Сильные решения

1. **Category-native proof до стилизации.** Даже без брендового объяснения очки, кейс, MagSafe circles и iPhone делают категорию и механизм узнаваемыми.
2. **Один объект как narrative spine.** Продукт переходит от hero к чертежу, folded state, macro details и use cases, сохраняя причинную связь между главами.
3. **Чёткая purchase priority.** Amazon CTA остаётся доступным в течение длинной страницы.
4. **Responsive art direction.** Hero и полноэкранные продуктовые изображения получают осмысленные mobile crops, а не простое уменьшение.
5. **Техническая и эмоциональная связка.** Line art объясняет устройство, studio photography продаёт форму и материал.
6. **Надёжная section evidence стратегия.** Сайт ясно показывает, почему fixed/sticky страницы следует документировать именованными viewport captures, а не stitched full-page screenshot.

## 11. Слабые решения и риски

- Full-page capture повторяет fixed/sticky слои и не отражает реальную последовательность.
- Fixed header не резервирует safe area и перекрывает крупные заголовки и product media.
- Почти все proof-bearing изображения имеют `alt=""`.
- Accessible name Amazon CTA в snapshot сокращён до “Order now at”.
- Character splitting дробит смысловые строки на отдельные буквы.
- Reduced-motion не предотвращает scroll-triggered character reveal.
- В DOM остаются скрытые support/waitlist forms и дополнительные H1, хотя активного входа в эти формы не найдено.
- На странице нет privacy, terms, warranty, shipping или returns route.
- Patent claim несогласован: hero говорит “patents pending”, а feature/footer — “protected by four … patterns”.
- Footer copyright остаётся 2023 при live-проверке и response `Last-Modified` 2026.
- Не опубликованы цена, lens strengths, material specification, warranty, certification или verifiable patent records.
- 5274 DOM nodes и 392 listeners — высокая цена для одностраничной истории одного физического продукта.

## 14. Reusable patterns

Ни один существующий pattern не получает положительный central source только на основании Minrims.

Полезные абстракции для дальнейшей проверки:

- **Product object as chapter continuity:** один объект меняет масштаб, состояние и контекст в каждой главе, но требует доказанных rights, semantic normal flow, responsive safe areas и static reduced-motion state.
- **Physical-state scroll theatre:** scroll используется для демонстрации folding/attachment, если каждый state остаётся понятен без choreography.
- **Category signal before decorative style:** механизм, поверхность и совместимое устройство должны объяснять категорию до графического украшения.
- **Section captures for sticky pages:** named viewport evidence предпочтительнее full-page stitching, если sticky layers повторяются.

## 15. Не копировать

Нельзя переносить:

- логотип Minrims;
- форму кейса и очков;
- технические чертежи;
- product photography и renders;
- Amazon branded CTA;
- patent wording;
- точную последовательность sticky scenes;
- фирменную комбинацию прозрачных очков, голубого iPhone и круглого белого кейса.

Допустимо переносить только очищенные принципы: единый объект как смысловая ось, чередование diagram и product photography, responsive crop governance и section-level evidence.

## 16. Уроки для будущего плагина DesignPro+

1. `category-signals-before-style` получает положительное evidence: Minrims показывает продуктовый механизм раньше декоративного языка.
2. `section-evidence-over-full-page` получает положительное evidence: stitched capture оказался повреждён повторяющимися sticky layers.
3. Minrims является контрпримером для `sticky-cta-safety` и `persistent-utility-must-reserve-content-space`.
4. Minrims является контрпримером для `reduced-motion-must-govern-autoplay`: scroll reveal включается после первоначального корректного reduced-motion state.
5. Minrims является контрпримером для `image-led-proof-needs-semantic-metadata`.
6. Не следует повышать maturity `asset-led-minimalism`, `shared-object-chapter-continuity` или других patterns без доказанных asset rights и полного выполнения `requires`.
7. Новый candidate rule для последующей проверки: `split-text-animation-needs-intact-semantics` — character/word splitting не должен разрушать единую семантическую строку или обходить reduced motion.
8. Physical-product storytelling требует отдельной проверки consistency для patent, compatibility, material и availability claims.

## 17. Источники и ограничения

Источники:

- live homepage https://minrims.com/;
- desktop 1440×900;
- tablet 768×900;
- mobile 390×844;
- narrow mobile 320×844;
- DOM/accessibility snapshot;
- computed CSS and section geometry;
- reduced-motion emulation before load and after scroll;
- runtime/console inspection;
- HTTP headers, `robots.txt` and `sitemap.xml`;
- selected section screenshots in `evidence/`;
- `evidence/browser-audit.json`.

Ограничения:

- исследована только homepage;
- Amazon purchase flow не открывался глубже destination link;
- формы, CAPTCHA, email и персональные данные не отправлялись;
- focus visibility/keyboard traversal остаются `insufficient_evidence`;
- loading-state contrast не тестировался;
- права на изображения, patent status, материалы, сертификация, цена и коммерческие показатели не подтверждены;
- full-page screenshots нельзя использовать как primary evidence из-за sticky/fixed artifacts;
- выводы фиксируют live-состояние на 2026-07-23 и не являются юридическим заключением.
