import {useEffect, useMemo, useRef} from "react";
import {geoPath, geoMercator} from "d3-geo";
import {select} from "d3-selection";
import {zoom, zoomIdentity} from "d3-zoom";

type Feature = GeoJSON.Feature<GeoJSON.Geometry, {id: string; name: string}>;

export function AccessibleGeoMap({features}: {features: Feature[]}) {
  const svgRef = useRef<SVGSVGElement>(null);
  const resetRef = useRef<() => void>(() => undefined);
  const projection = useMemo(
    () => geoMercator().fitExtent([[16, 16], [784, 484]], {type: "FeatureCollection", features}),
    [features],
  );
  const path = useMemo(() => geoPath(projection), [projection]);

  useEffect(() => {
    const svg = select(svgRef.current);
    const behavior = zoom<SVGSVGElement, unknown>()
      .scaleExtent([1, 6])
      .on("zoom.map", (event) => svg.select<SVGGElement>("g[data-map]").attr("transform", event.transform));
    svg.call(behavior).on("wheel.zoom", null);
    resetRef.current = () => { svg.call(behavior.transform, zoomIdentity); };
    return () => { resetRef.current = () => undefined; svg.on(".zoom", null); };
  }, []);

  const reset = () => resetRef.current();

  return <section aria-labelledby="map-title">
    <h2 id="map-title">Regional values</h2>
    <p id="map-description">Choose a region. The equivalent values follow the map.</p>
    <button type="button" onClick={reset}>Reset map</button>
    <svg ref={svgRef} viewBox="0 0 800 500" role="img" aria-describedby="map-description">
      <g data-map>{features.map((feature) =>
        <path key={feature.properties.id} d={path(feature) ?? undefined} tabIndex={0}>
          <title>{feature.properties.name}</title>
        </path>
      )}</g>
    </svg>
  </section>;
}
