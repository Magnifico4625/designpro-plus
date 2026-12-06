# Maxime Guillon — compact evidence note

- Source ID: `maximeguillon-com`
- URL: https://www.maximeguillon.com/
- Captured: 2026-07-17
- Reviewed: 2026-07-17
- Full report SHA-256: `4e35deb89dd3f346d2a380b07f0768960369904780cb41263e02d348fec6c9a6`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт достоин библиотеки как редкий пример **spatial biography walkthrough**. Пользователь не листает блоки, а подплывает к острову, входит в low-poly дом и проходит биографию автора через комнаты. React становится кружкой, HTML/CSS/Python — бытовыми предметами, сертификат Three.js — трофеем, shader experiment — экраном, social/CV/source — объектами финальной стены.

Индивидуальность очень высокая: это действительно не шаблонный лендинг. Но как портфолио сайт почти полностью исчезает для keyboard и assistive technology, не имеет статического маршрута и на mobile часто теряет композицию. Для DesignPro+ это ценный референс не только «как делать WebGL», но и когда нельзя позволять впечатляющему experiential layer становиться единственным интерфейсом.

## 10. Сильные решения

- **Spatial biography:** биография превращена в место, а не в набор секций.
- **Skills as environmental props:** технологии запоминаются через предметы с контекстом.
- **Category-native proof:** WebGL-портфолио непосредственно доказывает WebGL/Blender/GSAP competence.
- **Warm anti-tech art direction:** техническое мастерство показано без terminal/cyberpunk clichés.
- **Architectural sequencing:** дверь, комнаты и лестница создают настоящие narrative transitions.
- **Baked asset discipline:** один GLB и набор textures дают богатый мир без видеопотока.

## 11. Слабые решения и риски

- После загрузки accessibility tree содержит практически только “Scroll Icon”.
- Canvas не имеет role или accessible name.
- В DOM нет ни одной ссылки, кнопки или focusable control.
- Tab оставляет focus на `body`.
- SEO sections существуют, но скрыты через `display:none` и не являются fallback.
- Нет semantic routes к projects, contact, CV, source или social.
- Reduced motion не останавливает continuous rendering и не предоставляет static route.
- Mobile обрезает заголовки и теряет context.
- Нет progress, chapters, skip, back или restart controls.
- Large scroll delta может привести к clipping и contextless frames.
- 40 textures, GLB, Draco и continuous WebGL создают высокий GPU/network/maintenance cost.

## 14. Reusable patterns

- `spatial-biography-walkthrough` — последовательность мест кодирует главы личности, продукта или истории.
- `skills-as-environmental-props` — абстрактные компетенции становятся предметами с функциональной ассоциацией.
- `case-study-evidence-stack` здесь заблокирован: experiential proof не заменяет scope/outcome evidence.
- Общий урок к `semantic-metaphor-system`: дом действительно управляет контентом, но метафора должна иметь доступный translation layer.

## 15. Не копировать

Нельзя переносить Maxime’s World, остров, модель дома, room layout, baked textures, React/Three.js mugs, soap/bottle props, trophies, education text, music posters, shader screen, social wall, exact camera path и personal biography. Переносима только абстракция: spatial chapter, environmental prop semantics и parallel semantic route.

## 16. Уроки для будущего плагина DesignPro+

1. WebGL direction разрешать только после ответа, почему пространство является category-native proof.
2. Любой canvas-only опыт обязан иметь равноценный semantic HTML route с projects, skills, contact и outcomes.
3. Spatial timeline требует progress, chapter labels, skip, back, restart и прямые routes.
4. Wheel delta нужно clamp/normализовать, чтобы нельзя было пройти камерой сквозь geometry.
5. Mobile требует отдельной camera composition и safe zones, а не только изменения aspect ratio.
6. Reduced-motion должен переключать опыт в static chapter mode, а не лишь подтверждать media query.
7. WebGL capability/failure/low-power states проектируются до 3D-production.
8. Environmental props должны иметь текстовые equivalents и semantic links.
9. Visual originality, information accessibility и proof completeness оцениваются отдельно.
10. Experiential portfolio доказывает craft, но case evidence все равно требует role, scope, process и outcome.

## 17. Источники и ограничения

Проверены live canvas, desktop/mobile camera route, loading state, door, rooms, skills, certification, education, shader display, social/source wall, keyboard, accessibility tree, hidden SEO content, asset inventory и emulated reduced motion. Сырые материалы находятся в `.cloner-worktrees/maximeguillon-com/docs/research/maximeguillon.com/`.

Исследование не подтверждает ownership проектов, certification status, education, repository mapping или успешность каждого pointer-only target. Визуальные цвета приблизительно нормализованы по screenshots; WebGL type metrics оставлены unknown. Чужой GLB и textures не скачивались в библиотеку.
