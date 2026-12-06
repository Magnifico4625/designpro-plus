# React integration

Preferred ownership model:

1. React owns semantic HTML, SVG nodes, filters, legend and selected state.
2. D3 pure functions compute scales, paths, ticks, layouts and interpolators.
3. A ref/effect owns only imperative zoom, brush, drag or simulation behavior.
4. Cleanup stops simulations/timers and removes namespaced listeners.

Avoid `select(container).append(...)` for a subtree React also reconciles. If a
Canvas is used, keep its data, focusable controls, status and fallback in React
or source HTML. Keep per-frame force positions outside React state; publish only
meaningful settled or selected state at a bounded rate. Resize from the
container and preserve the data domain when changing renderer dimensions.
