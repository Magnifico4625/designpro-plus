# Elite Hockey HQ — compact evidence note

- Source ID: `elitehockeyhq-com`
- URL: https://www.elitehockeyhq.com/
- Captured: 2026-07-15
- Reviewed: 2026-07-15
- Full report SHA-256: `f1db4a9f50fb4106cc4f667841db72fbd6a80777453f2310af8967e07ed19fb2`

This note contains normalized analysis, reusable observations, risks, and non-copy boundaries. It does not bundle source assets.

## 2. Краткий вердикт

Сильный образец направления **sports performance command center**. Сайт не украшает обычный SaaS хоккейной графикой, а строит визуальный язык из сезонных циклов, readiness-сигналов, нагрузки, тренировочных модулей и позиционной специализации. Он заслуживает включения в библиотеку, но testimonial-заглушка и визуально чужой блок Insights показывают незавершенность общей системы.

## 10. Сильные решения

1. **Product-native proof:** dashboard демонстрирует настоящий тип решения.
2. **Season-structured narrative:** продукт объясняется через полный тренировочный цикл.
3. **Domain signal palette:** cyan, telemetry и status labels имеют функциональный смысл.
4. **Position-based segmentation:** аудитория разделена по задачам на льду.
5. **System comparison:** ценность выражена через целостный workflow.
6. **Athletic plus analytical typography:** сила и точность работают совместно.
7. **Low-media originality:** индивидуальность достигнута без зависимости от большой фотосъемки.

## 11. Слабые решения и риски

- Заголовок testimonials обещает доказательства, но внутри стоит «coming soon».
- Insights переключается на Lexend и другую карточную систему: явный design-system drift.
- 44 script resources и 161 asset/request entry требуют performance-аудита.
- Mobile-страница длиннее 17 тыс. px.
- Fixed CTA перекрывает контент и конкурирует с локальными CTA.
- League marquee может восприниматься как endorsement, если связи не подтверждены.
- Dynamic metrics требуют ясной маркировки demo-state.
- Пять-шесть шрифтовых ролей повышают стоимость и риск непоследовательности.

## 14. Reusable patterns

- **Performance-dashboard-as-proof:** показывать реальные доменные сигналы вместо декоративного mockup.
- **Season-structured-storytelling:** строить narrative вокруг естественного жизненного цикла продукта.
- **Audience-by-role-grid:** сегментировать по задачам и позициям.
- **Integrated-system-comparison:** сравнивать последствия fragmented и unified workflow.
- **Telemetry display protocol:** mono-labels, status color и крупные display-обещания.
- **Intent-activated conversion bar:** показывать persistent CTA только после проявленного scroll-intent и резервировать safe area.
- **Low-media category-native design:** получать оригинальность из языка профессии, а не из чужой фотосъемки.

## 15. Не копировать

Логотип Elite Hockey HQ, тексты, league names как доказательство без разрешения, точный athlete dashboard, proprietary fonts, продуктовую таксономию, динамические показатели и уникальное сочетание cyan/red/technical grid. Нельзя переносить заявления о readiness и performance без валидной модели данных.

## 16. Уроки для будущего плагина DesignPro+

1. Добавить отдельный archetype sports-performance-command-center.
2. Выбирать category signals до выбора декоративного стиля.
3. Требовать product-native proof asset для dashboard-led направлений.
4. Поддерживать narrative по season/lifecycle, а не только стандартный feature funnel.
5. Ввести audience segmentation по jobs/roles.
6. Проверять social-proof completeness: placeholder снижает доверие сильнее, чем отсутствие секции.
7. Ввести design-system drift audit для legacy-блоков.
8. Ограничивать шрифтовые роли и объяснять назначение каждой.
9. Для sticky CTA проверять overlay, safe area, activation moment и конкуренцию действий.
10. Разрешать low-media premium-направление, если доменная система достаточно выразительна.
11. Не считать league/client labels доказательством без подтвержденного контекста.
12. В scorecard различать visual originality и system coherence: здесь первая высокая, вторая снижена Insights-блоком.

## 17. Источники и ограничения

Проверены live DOM, computed styles, CSS variables, desktop/mobile section screenshots, desktop Train menu, scroll-состояния fixed CTA, asset inventory и accessibility signals. На странице обнаружены 161 resource/request entry: 44 scripts, 6 fonts, 5 images, 2 stylesheets и 104 other/API entries; 7 SVG, без canvas и video. Язык документа en, видимых unnamed buttons/links не найдено, найдено 10 reduced-motion rules. Product-module switching и визуальный open-state mobile menu остались неподтвержденными. Сырые asset bundles не включались в коммит.
