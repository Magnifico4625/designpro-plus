# Zain Arts — compact evidence note

- Source ID: `zainarts-framer-website`
- URL: https://zainarts.framer.website/
- Captured: 2026-07-26
- Reviewed: 2026-07-26
- Full report SHA-256: `23ba44501d1021fa939ef13f788fb7b6f8151108a4f15e44db888b21a78652f7`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Zain Arts полезен библиотеке как выразительная композиционная гипотеза, близкая к `artifact-first-capability-tour`: cinematic cosmic hero и насыщенные project artifacts сначала создают желание, затем profile, app collection, resume, certificates, tools, skills и крупные project modules объясняют capability. Полноценное taxonomy assignment не подтверждено, потому что outcome chapters отсутствуют, а contact routes сломаны. Визуальная система хорошо рекомпонуется на 768, 390 и 320 px, проекты сериализуются без document overflow, а carousel использует native labeled buttons.

Но доказательная архитектура ненадежна. Meaningful images почти везде имеют пустой `alt`; `Radio Orchid` ведет к другому проекту; tool и experience cards повторяют unrelated Framer referral; email и phone routes сломаны. Hero/role autoplay продолжает работу при reduced motion и не имеет паузы, а menu trigger остается без role/name/state и не закрывается Escape. Сайт заслуживает включения как сильный visual/interaction reference и как контрпример отсутствия route, semantic и attribution governance.

## 10. Сильные решения

1. **Artifact-first opening.** Проектные media и custom wordmark быстро устанавливают характер автора.
2. **Capability expansion.** После эмоционального hero появляются profile, resume, certificates, tools и skills.
3. **Art-directed project modules.** Каждый featured project получает собственный visual world, сохраняя общий dark shell.
4. **Responsive serialization.** Project и About cards переходят в логичный mobile order без document overflow.
5. **Keyboard-operable carousel foundation.** Six-page collection использует named buttons с Enter/Space, хотя active state не объявлен.
6. **Clean closed navigation state.** Закрытые menu links удаляются из exposed DOM.
7. **Выразительный personal descriptor.** Cosmic collage, angular wordmark и product media образуют узнаваемую систему без необходимости создавать новую taxonomy.

## 11. Слабые решения и риски

- Homepage: 65 из 67 images имеют пустой `alt`.
- Projects: 10/10 images empty-alt; About: 12/12 desktop и 13/13 mobile.
- Logo link не имеет accessible name.
- Spotify iframe имеет пустой `title`.
- `Radio Orchid` открывает Behance record `Orchestra Website Design`.
- Все tool cards и experience records на About ведут к одному unrelated Framer referral.
- На сайте нет consistent on-site case stack с problem, role, process, validation, outcome и attribution.
- Hero/role autoplay игнорирует reduced motion и не имеет pause/stop.
- Menu trigger несемантичен, state не объявляется, Escape не работает.
- Carousel не сообщает current page.
- Visible email ведет на `https://zaintahir269@gmail.com/`, phone имеет пустой `href`.
- Copy defects: `Education & Certifcations`, `Fiver`, `Radio Orchidndie Music Website`, `Dream Interprestation App`.
- Hydration/runtime errors повышают maintenance risk.
- Employment, role, certificate и outcome claims не получили полной независимой верификации.

## 14. Reusable patterns

### Artifact-first capability tour — неполная гипотеза

Оригинальные artifacts создают желание, после чего resume, tools, skills и project descriptions объясняют delivery capability. До reusable taxonomy pattern не хватает outcome chapters, рабочих conversion routes, ownership/credit boundary и semantic alternatives.

### Ambient canvas to editorial chapters

Cinematic hero может переходить в statically readable normal-flow sections. Ambient motion должен иметь reduced-motion fallback, pause и failure-safe rendering.

### Art-directed project shell

Разные project worlds можно удержать общими typography, radii и dark surfaces. Shared module protocol должен сохранять route integrity и mobile order.

### Responsive poster recomposition

Wide floating composition на narrow viewport превращается в intentionally clipped poster, но primary text, controls и actions остаются внутри document width.

## 15. Не копировать

Нельзя переносить имя Zain Tahir, wordmark, star-field composition, project images, resume, certificates, employment records, Spotify playlist, тексты или exact cosmic-purple identity. Ownership и team attribution project artifacts не документированы последовательно.

Нельзя копировать empty-alt imagery, uncontrolled autoplay, custom unnamed menu trigger, отсутствующий carousel current state, wrong/reused destinations, broken contact links и runtime/hydration defects.

## 16. Уроки для будущего плагина DesignPro+

1. Cosmic visual language хранить как descriptor/variant, а не создавать taxonomy id по одному personal portfolio.
2. Близкая к `artifact-first-capability-tour` композиция не получает taxonomy assignment без outcome chapters, рабочих conversion routes, semantic metadata и explicit authorship/team boundary.
3. Portfolio route audit обязан сверять label с destination title, а повторяющийся referral среди разных cards считать блокирующим дефектом.
4. Empty `alt` на meaningful logo/project media блокирует image-led proof независимо от visual quality.
5. Reduced-motion должен останавливать role rotation и hero media changes.
6. Autoplay motion требует pause/stop и static initial state.
7. Native labeled carousel buttons — правильная база, но DesignPro+ должен требовать announced current state.
8. Closed menu removal не закрывает open-state audit: нужны role/name, `aria-expanded`, focus placement, Escape и restoration.
9. Fixed ambient canvas можно считать responsive только после 320/390/768 проверки semantic order и overflow.
10. Contact coherence audit должен нормализовать `mailto:`/`tel:` и отвергать HTTPS pseudo-email или empty href.
11. Strong project imagery не заменяет on-site evidence stack с role, process, validation, outcome и attribution.
12. Hydration/runtime logs должны влиять на implementation risk, даже если визуальный route формально отрисовался.

## 17. Источники и ограничения

Источники: публичные `/`, `/projects`, `/about`, внешние project destinations, accessibility/DOM snapshots, token/style audits, keyboard carousel test, menu open/closed/Escape states, normal/reduced-motion timing, responsive audits и console logs.

Ограничения:

- form и first-party data collection не обнаружены;
- email, phone, social messaging, login, purchase и персональные данные не использовались;
- employment, certificate legitimacy, `Designing Since — Y:2019`, team roles, ownership и outcomes полностью независимо не проверялись;
- external project records проверялись как публичные destinations, но не как доказательство business impact;
- no-JS и low-power fallback отдельно не проверялись;
- headline-only raster semantics и destructive split text не доказаны;
- screenshots 1440 × 900 и 390 × 844 исключены из visual evidence из-за compositor repeat;
- выводы относятся к live-состоянию 2026-07-26;
- в будущие продукты допустимо переносить только абстрактные patterns и decision rules.
