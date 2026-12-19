#!/usr/bin/env python3
"""GeoJSON -> SVG for What If Hindi map scenes.

Usage:
  python tools/geojson_to_svg.py --country India --out assets/maps/india.svg \
      --highlight "Delhi,Uttar Pradesh,Madhya Pradesh" \
      --markers "Delhi:77.21,28.61;Jhansi:78.57,25.45;Gwalior:78.18,26.22;Kanpur:80.33,26.45;Lucknow:80.95,26.85"

Inputs: Natural Earth admin-1 (`assets/maps/ne_50m_admin1.geojson`) or countries
(`assets/maps/ne_50m_countries.geojson`, `ne_110m_countries.geojson`), or the
repo's India GeoJSON. Output: a single SVG with a path per region, highlighted
regions and labelled markers. No network access.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from pyproj import Transformer
from shapely.geometry import shape, mapping, Point
from shapely.ops import transform

ROOT = Path(__file__).resolve().parents[1]


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def props_name(p: dict) -> str:
    return p.get("name") or p.get("NAME") or p.get("ADMIN") or p.get("admin") or p.get("NAME_1") or ""


def proj_setup(lon0: float, lat0: float):
    # Local equirectangular projection centred on the region, so maps are not stretched.
    fwd = Transformer.from_crs("EPSG:4326", f"+proj=eqc +lat_0={lat0} +lon_0={lon0} +datum=WGS84 +units=m +no_defs", always_xy=True)
    return fwd


def path_from_geom(geom, fwd, sx: float, sy: float, ox: float, oy: float, precision: int = 1) -> str:
    parts = []
    geoms = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    for poly in geoms:
        if poly.geom_type != "Polygon":
            continue
        coords = list(poly.exterior.coords)
        if not coords:
            continue
        projected = [fwd.transform(lon, lat) for lon, lat in coords]
        pts = [(ox + x * sx, oy - y * sy) for x, y in projected]
        d = "M" + " L".join(f"{x:.{precision}f},{y:.{precision}f}" for x, y in pts) + " Z"
        parts.append(d)
    return " ".join(parts)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=str(ROOT / "assets/maps/ne_50m_admin1.geojson"))
    ap.add_argument("--country", default="India")
    ap.add_argument("--out", required=True)
    ap.add_argument("--highlight", default="", help="comma-separated region names")
    ap.add_argument("--markers", default="", help="Name:lon,lat;Name:lon,lat")
    ap.add_argument("--width", type=int, default=1000)
    ap.add_argument("--height", type=int, default=1000)
    args = ap.parse_args()

    data = read_json(Path(args.input))
    features = data.get("features", [])
    country = args.country.lower()
    selected = []
    for f in features:
        p = f.get("properties", {})
        admin = (p.get("admin") or p.get("ADMIN") or p.get("country") or "").lower()
        name = props_name(p)
        if admin == country or name.lower() == country:
            selected.append(f)
    if not selected:
        raise SystemExit(f"No features found for country={args.country}")

    # Bounds
    minx = miny = float("inf")
    maxx = maxy = float("-inf")
    for f in selected:
        g = shape(f["geometry"])
        bx = g.bounds
        minx = min(minx, bx[0]); miny = min(miny, bx[1]); maxx = max(maxx, bx[2]); maxy = max(maxy, bx[3])
    cx = (minx + maxx) / 2
    cy = (miny + maxy) / 2
    fwd = proj_setup(cx, cy)
    # Projected bounds
    corners = [fwd.transform(x, y) for x in (minx, maxx) for y in (miny, maxy)]
    xs = [c[0] for c in corners]; ys = [c[1] for c in corners]
    px0, px1 = min(xs), max(xs); py0, py1 = min(ys), max(ys)
    spanx = px1 - px0 or 1
    spany = py1 - py0 or 1
    pad = 0.04
    scale = min(args.width * (1 - 2 * pad) / spanx, args.height * (1 - 2 * pad) / spany)
    ox = args.width / 2 - (px0 + px1) / 2 * scale
    oy = args.height / 2 + (py0 + py1) / 2 * scale

    highlight = {h.strip().lower() for h in args.highlight.split(",") if h.strip()}
    paths = []
    for f in selected:
        p = f.get("properties", {})
        name = props_name(p)
        g = shape(f["geometry"])
        d = path_from_geom(g, fwd, scale, scale, ox, oy)
        cls = "region highlight" if name.lower() in highlight else "region"
        paths.append(f'  <path class="{cls}" data-name="{name}" d="{d}"/>')

    markers = []
    for item in args.markers.split(";"):
        item = item.strip()
        if not item:
            continue
        name, ll = item.split(":", 1)
        lon, lat = map(float, ll.split(","))
        x, y = fwd.transform(lon, lat)
        sx = ox + x * scale
        sy = oy - y * scale
        markers.append(f'  <g class="marker" data-name="{name}" transform="translate({sx:.1f},{sy:.1f})"><circle r="7"/><text x="16" y="6">{name}</text></g>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{args.width}" height="{args.height}" viewBox="0 0 {args.width} {args.height}">
  <g class="regions">
{chr(10).join(paths)}
  </g>
  <g class="markers">
{chr(10).join(markers)}
  </g>
</svg>
'''
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    print(f"wrote {out} ({len(paths)} regions, {len(markers)} markers)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
