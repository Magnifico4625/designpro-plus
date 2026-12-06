# Stack and renderer selection

Captured 2026-08-08. D3 7.9.0 is the pinned research baseline; verify current
package compatibility in the target repository before installation.

| Need | Default | Escalate when |
|---|---|---|
| Standard business chart | Existing accessible chart system | Bespoke geometry or interaction is product-critical |
| Custom axes, shapes, layouts | D3 modules + SVG | Measured DOM/layout cost exceeds the target budget |
| Dense 2D marks | D3 math + Canvas | Canvas draw/update cost or data volume needs GPU |
| Projected thematic map | `d3-geo` + SVG/Canvas | Tiles, terrain, globe or very large live layers are required |
| Slippy basemap and layers | MapLibre + deck.gl where useful | Globe/terrain/time-dynamic 3D requires Cesium |
| Spatial 3D data | `$direct-production-3d` with D3 only as data math | The meaning gate does not justify realtime depth |

Import modules instead of the `d3` umbrella when bundle control matters. D3
owns data transforms, geometry and bounded behavior; the chosen renderer owns
pixels. Never add Three.js only because a D3 visualization feels visually flat.
