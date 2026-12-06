# Performance, mobile and accessibility

Do not use universal mark-count thresholds. Benchmark the actual geometry,
labels, device and interaction. Record data bytes, decoded records, visible
marks, DOM nodes, update p95, long tasks, memory where available and user-input
latency. SVG is often preferable until DOM/layout becomes the measured limit;
Canvas trades element semantics for density; WebGL adds lifecycle and fallback
cost.

Required routes:

- semantic table/list and current-view description;
- keyboard access to filters, selection, zoom/reset and equivalent values;
- non-color encoding and legible contrast;
- mobile recomposition with no hover dependency;
- reduced-motion final states;
- loading, empty, stale, error, offline/no-JS fallback;
- resize/remount cleanup and stable selected-state deep links.

Aggregation must not conceal important outliers without disclosure. Sampling,
binning, simplification and topology changes belong in the data receipt.
