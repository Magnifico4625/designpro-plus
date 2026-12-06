# Alan Schaller — compact evidence note

- Source ID: `alanschaller-com`
- URL: https://www.alanschaller.com/
- Captured: 2026-07-21
- Reviewed: 2026-07-21
- Full report SHA-256: `e00b5bd314ff503cd74fdde69952f46f7959ded9a6d146fdb69999cfb042f703`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт
Сильный desktop-референс авторской фотогалереи и обязательный негативный пример mobile. На desktop авторство создают тональный ритм, геометрия и кадрирование, а не UI. На 390 px все проверенные маршруты сохраняют width 1092 px: horizontal scroll и обрезание колонок - critical defect, не editorial-приём.

## 10. Сильные решения
1. Серии формируют авторство светом, силуэтами, кругами, диагоналями и aspect ratio.
2. Unequal mosaic кодирует иерархию категорий без одинаковых cards.
3. Quiet sticky UI не конкурирует с работами.
4. Собственные series, books/campaigns, portrait и social создают реальные proof assets.
5. Canvas, WebGL и HTML video не наблюдались: эффект достигается media, crop и layout.

## 11. Слабые решения и риски
- Mobile: fixed-width 1092 px на 390 px.
- Contrast: biography почти не читается.
- Семантика: нет H1; Metropolis имеет 6 empty alt из 7, Portraits 7 из 8; остальные alt часто raw filenames.
- Timed gallery без найденной pause/stop; reduced-motion slideshow не подтверждён.
- Street Safari ведёт на Portraits; project cards не deep-link.
- Leica/teNeues quotes, 30 solo shows и renowned claim требуют source/date/provenance.
- Featured Projects не показывает роль, клиента, результат или deep case route.

## 14. Reusable patterns
- Tonal-shape-led gallery rhythm: класть однородные фото по tonal mass, geometry и aspect ratio; блокировать для разнородных assets.
- Unequal media mosaic as category map: разный category-weight, но unique route и accessible name для tile.
- Quiet floating navigation: для длинной media-first страницы при независимых contrast/focus states.
- Artifact-first proof: собственные работы вместо logo strips, но коммерческое решение требует role/context/case route.
Все - candidate/low до cross-site review.

## 15. Не копировать
Не переносить фотографии, порядок/crops, portrait, wordmark, biography, claims/quotes, series names, конкретные mosaics, texture или visual signature Alan Schaller. Использовать лишь абстрактные принципы с собственными assets.

## 16. Уроки для будущего плагина DesignPro+
1. fixed-canvas-needs-mobile-recomposition: min-width desktop canvas становится named mobile reading order; horizontal scroll не adaptation.
2. text-over-texture-needs-contrast-state: text-over-media проходит audit во всех viewport/crop/loading states.
3. tonal-shape-led-gallery-rhythm: рекомендовать sequencing лишь при качественных классифицированных assets.
4. Coherence audit проверяет tile-route integrity, semantic alt/caption, H1, claim provenance, pause/stop и reduced-motion.
5. Не выбирать monochrome premium до проверки category-native proof assets, прав и авторского контекста.

## 17. Источники и ограничения
Источники: EVIDENCE_BRIEF.md, RULE_PREFLIGHT.md и desktop/mobile screenshots, 2026-07-21. Rule coverage: category-signals-before-style confirmed; proof-assets-before-trust-heavy confirmed; editorial-photography-trust-sequence counterexample; image-led-proof-needs-semantic-metadata blocked; authority-claims-need-consistent-record insufficient_evidence; project-index-routes-must-match-record blocked; autoplay-media-needs-control blocked; reduced-motion-must-govern-autoplay blocked; closed-overlay-content-must-be-inert not_applicable; long-mobile-story-needs-wayfinding counterexample; first-party-data-collection-needs-first-party-policy not_applicable; image-text-contrast blocked. Новый browser-сбор не выполнялся; hover, keyboard, focus, performance и destinations не перепроверялись. Claims сайта не являются независимо установленными фактами.
