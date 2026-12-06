# Metajive — compact evidence note

- Source ID: `metajive-com`
- URL: https://www.metajive.com/
- Captured: 2026-07-17
- Reviewed: 2026-07-17
- Full report SHA-256: `4df4e77153b7a9ba0128c3f62bc2f239cba65fe2e2c43061640ca604880cd606`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Metajive достоин библиотеки как сильный пример **kinetic grid editorial agency portfolio**. Это не галерея одинаковых карточек: сайт сначала продает диапазон задач через пять пар «действие + результат», синхронизирует их с разнохарактерными клиентскими медиа, затем превращает Google, Nike, Lyft, HP и VideoAmp в огромный типографический индекс.

Настоящая ценность проявляется глубже. Кейс HP связывает проблему, роль агентства, услуги, процесс, визуальные артефакты, mobile-адаптацию, тестирование, результаты и отзыв. При этом live-страница содержит серьезный coherence-дефект — в HP-метрики подмешан текст Nike Run Club. Поэтому сайт одновременно дает DesignPro+ сильный паттерн доказательного кейса и убедительный анти-паттерн проверки контентной целостности.

## 10. Сильные решения

- **Kinetic capability-media hero:** каждое действие получает объект и клиентский визуальный пример.
- **Typographic project index:** плотный портфель читается быстрее card wall и сохраняет эффектность.
- **Stable parent grid:** клиентские айдентики меняются, оболочка не теряет coherence.
- **Case-study evidence stack:** проблема → роль → услуги → процесс → артефакты → результат → testimonial.
- **Responsive mode change:** mobile не повторяет desktop-строки, а превращает их в самостоятельную card narrative.
- **Compact persistent CTA:** Work with us остается заметным без отдельного sticky conversion bar.

## 11. Слабые решения и риски

- HP case содержит подтвержденный Nike Run Club paragraph внутри “Higher engagement”.
- Quantified claims не дают полного периода, denominator, methodology и independent source.
- Reduced-motion не прекращает весь motion и autoplay.
- Closed mobile menu остается в accessibility tree и focus model не объявлен через `aria-expanded`.
- Case-study carousels создают повторяющиеся numbered groups в accessibility tree.
- 12 videos, многочисленные Next chunks и custom scrolling повышают performance/regression cost.
- Rotating hero может скрыть часть proposition от пользователя, который не ждет следующий state.
- Длинная mobile-страница не имеет local wayfinding.

## 14. Reusable patterns

- `kinetic-capability-media-hero` — verb, object and proof asset rotate as one capability statement.
- `typographic-project-index` — oversized project names create a fast portfolio scan; media is secondary detail.
- `case-study-evidence-stack` — service case links decision context, process, artifacts and measurable outcomes.
- `unequal-media-mosaic` получает второе независимое подтверждение: unequal regions express hierarchy rather than accidental collage.
- `trust-ladder` получает agency-вариант: named work → service scope → outcome case → credentialed testimonial.

## 15. Не копировать

Нельзя переносить логотип Metajive, Söhne-лицензию без проверки, конкретные verb pairs, Google/Nike/Lyft/HP/VideoAmp marks, campaign media, HP testimonial, metrics, case copy и exact project compositions. Переносимы grid logic, proof sequence, hierarchy and responsive transformation.

## 16. Уроки для будущего плагина DesignPro+

1. Для agency portfolio сначала проверять наличие минимум трех case evidence layers, а не только известных client labels.
2. Разрешать kinetic capability hero только когда каждый state связан с отличимым service outcome и реальным proof asset.
3. Portfolio index может быть типографическим, если media сохраняет accessible route и mobile получает самостоятельную композицию.
4. Case-study generator обязан проверять client/entity consistency между заголовком, metrics, captions, testimonial и FAQ.
5. В quantified case proof период, denominator, comparison baseline и source owner обязательны даже при убедительном результате.
6. Reduced-motion должен управлять autoplay, timed rotation, transforms и hidden states одной общей политикой.
7. Closed overlay должен быть `inert` и отсутствовать в accessibility tree до открытия.
8. Originality и visual coherence нельзя считать доказательством content coherence.
9. Client identities должны жить внутри стабильного parent shell, а не переписывать навигацию и type roles.
10. Большая mobile-длина требует section routes или progress даже при наличии глобального menu.

## 17. Источники и ограничения

Проверены public homepage, mobile menu и HP case study; сохранены desktop/mobile section screenshots, DOM snapshots, computed styles, video/control state, custom scroll geometry и emulated reduced motion. Сырые данные находятся в `.cloner-worktrees/metajive-com/docs/research/metajive.com/`.

Исследование не подтверждает client relationships, analytics, awards, testimonial permission, A/B methodology, SEO claims или коммерческий результат. Динамический hero менялся во время захвата; screenshots являются dated evidence конкретных состояний. Чужие media используются только для анализа и не предназначены для генерации DesignPro+.
