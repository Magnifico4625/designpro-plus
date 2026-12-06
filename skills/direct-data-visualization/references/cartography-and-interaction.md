# Cartography and interaction

`d3-geo` reads spherical GeoJSON, projects it and can produce SVG path data or
draw to a Canvas context. Record projection, fit extent, clipping, precision,
data coverage and simplification. Check antimeridian crossings and GeoJSON
winding before blaming the renderer.

Use choropleths for normalized rates, not raw totals unless area/population bias
is intended and disclosed. Use proportional symbols when absolute magnitude is
the question. Provide legend, units, source, timestamp and missing-data key.

`d3-zoom` supports pointer, wheel and pinch on HTML, SVG and Canvas. Constrain
scale/translation, provide reset and keyboard alternatives, and keep page wheel
scrolling available unless the visual is deliberately focused. Remove
namespaced listeners on teardown. Brush and drag need touch targets, focusable
equivalents and a textual current-selection status.

TopoJSON may reduce repeated geographic topology, but its provenance and
license remain project responsibilities. D3 is not a tile provider.
