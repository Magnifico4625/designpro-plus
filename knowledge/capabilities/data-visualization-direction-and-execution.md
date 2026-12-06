# Data visualization direction and execution

Status: `eligible-for-plugin`

Admitted: 2026-08-08

Kind: procedure

## Decision

Admit a bounded D3/data-visualization procedure with renderer selection,
cartographic truth, React ownership, source/rights, accessibility, performance,
mobile degradation and lifecycle gates.

## Evidence

Official D3 7.9 documentation establishes modular scales, shapes, selections,
interaction, layouts and spherical GeoJSON projection. Official module docs
cover data join, zoom/pan/pinch, geo clipping/winding, force lifecycle and
hierarchy. Official MapLibre, deck.gl and Cesium boundaries prevent D3 from
being misused as a tile, large-layer, globe or terrain engine. The bundled
validator rejects unresolved sources, missing data rights, absent semantic
fallback, scroll traps and incomplete cleanup.

## Limits

This admission verifies the procedure and machine-readable plan, not a universal
runtime or the statistical correctness of a project dataset. Every project must
measure its real marks, labels, devices and interactions and inspect rendered
output. Geodata licenses, attribution, freshness and projection suitability
remain project responsibilities.
