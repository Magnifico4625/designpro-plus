# Nikola Radeski — compact evidence note

- Source ID: `nikolaradeski-com`
- URL: https://nikolaradeski.com/
- Captured: 2026-07-26
- Reviewed: 2026-07-26
- Full report SHA-256: `77f6fdac21289a2eac434894b2f5f11991e749a8987ff851b1766445c78fcf04`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сайт силён как узнаваемая персональная оболочка: светлый геометрический video hero, крупное имя, последовательный capability resume, единый оранжевый сигнал и компактная conversion-зона формируют цельный образ автора. В библиотеку он полезен прежде всего как контрпример того, что визуальная насыщенность, количество работ, отзывов и наград ещё не создают доказательный portfolio system.

Главный недостаток — почти весь proof остаётся first-party утверждением. Portfolio route — безымянная image gallery без project records и case depth; 165 из 166 изображений имеют пустой alt; aggregate metrics и award claims не имеют source registry; форма собирает персональные и project data без first-party privacy/terms routes. Сайт заслуживает включения с высоким accessibility/proof risk, но не как положительный `evidence-led-agency-portfolio`.

## 10. Сильные решения

1. Hero быстро связывает имя, лицо, роль и location в одном узнаваемом state.
2. Capability chapters используют стабильный contract, поэтому восемь дисциплин легко сравнивать.
3. Orange accent экономно связывает CTAs, ratings и highlights.
4. Awards, experience и testimonials разделены на разные proof modes вместо одной card wall.
5. Contact form квалифицирует два user intents: project и recruiter.
6. Mobile hero действительно рекомпонуется, сохраняя primary identity без horizontal panning.
7. Section-level structure остаётся понятной даже когда motion capture ненадёжен.

## 11. Слабые решения и риски

- 11/12 homepage images и 165/166 portfolio images имеют empty alt.
- Portfolio archive не связывает images с project names, roles, credits, routes или outcomes.
- `13+`, `600+`, `130+`, `100%`, certificates и Top Voice claims не имеют visible methodology/source register.
- Awards смешивают wins, nominees, highlights и favorites без category, winning work и source URL.
- Testimonials не показывают organization, independent source route или permission record.
- Service-outcome quote о мгновенном росте не имеет baseline/method/attribution boundary.
- Reduced motion не останавливает autoplay video.
- Videos не имеют pause/stop controls.
- Closed drawer остаётся в accessibility tree.
- Mobile carousel выводит 61 focusable dot.
- Два responsive form copies повторяют ids и field model.
- Форма использует GET и собирает personal/project data без privacy/terms/controller disclosure.
- Long WordPress/Avada runtime усложняет capture, performance и maintainability.

## 14. Reusable patterns

Допустимые абстракции без переноса бренда:

- identity hero: portrait marker + oversized name + compact role/location;
- repeated capability chapter contract;
- neutral surface system with one restrained signal color;
- split recruiter/project qualification;
- section-level screenshot strategy for long motion-heavy pages.

Не считать положительными reusable patterns:

- unsupported metric strip;
- anonymous portfolio gallery;
- 61-dot mobile pagination;
- autoplay without controls;
- closed drawer without inertness.

## 15. Не копировать

Не переносить:

- имя, портрет, тексты, CV, experience history, testimonials и contact data;
- project imagery, client artifacts, logos и proprietary media;
- exact hero video, award labels и badges;
- exact General Sans/Clash/Gloria composition as identity;
- orange/gray brand treatment as a ready-made theme;
- first-party claims без источников;
- empty-alt gallery, uncontrolled autoplay, non-inert drawer и policy-less form.

## 16. Уроки для будущего плагина DesignPro+

1. Broad capability portfolio требует project-record layer до выбора trust-heavy direction.
2. Filterable image archive нельзя классифицировать как case-study system.
3. Metric strip должен блокироваться при отсутствии period, denominator, source owner и reviewed date.
4. Award proof требует отдельного result type для win, nomination, highlight и favorite.
5. Large testimonial sets должны использовать prev/next, grouped progress или browseable list, а не десятки focusable dots.
6. Compact mobile header не компенсирует closed drawer, остающийся в accessibility tree.
7. Ambient hero video должен иметь pause, reduced-motion и static fallback.
8. Form direction нельзя считать complete без first-party privacy/terms and processor disclosure.
9. Section evidence надёжнее full-page capture на длинных sticky/motion WordPress pages.

Новый central pattern или decision rule не требуется: все наблюдения покрываются существующими entries.

## 17. Источники и ограничения

Источники:

- live homepage и `/portfolio/`, 2026-07-26;
- section screenshots 1440 × 720;
- mobile hero 390 × 720;
- DOM snapshots and audits;
- computed style/token inventory;
- repeated normal/reduced-motion samples;
- closed-overlay, form, image, link, video и carousel inventories.

Ограничения:

- full-page captures ненадёжны из-за document length и runtime load;
- portfolio screenshot не продвигается;
- 320/768, open-menu keyboard flow, carousel Enter/Space, no-JS и low-power states не завершены;
- production form не отправлялась;
- award/testimonial/image ownership не проверены вне first-party site;
- внешняя provenance и legal status остаются unknown.
