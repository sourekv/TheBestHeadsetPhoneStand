"""Rebuild the phone holder of Helg's stand as a thick band matching the frame.

Reads original/the-best-headset-phone-stand.3mf (not in git, download it from
Printables), keeps the headset frame, removes the thin phone holder and adds a
new one. Writes output/headset-phone-stand.stl.

Needs: pip install numpy trimesh manifold3d shapely

Axes: X forward (the phone faces +X), Y width, Z up. Units mm.
Original model: Helg (Helgaiden) and others, CC BY-NC-SA 4.0, see README.
"""
import pathlib
import xml.etree.ElementTree as ET
import zipfile

import manifold3d as mf
import numpy as np
import trimesh
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "original" / "the-best-headset-phone-stand.3mf"
OUTPUT = ROOT / "output" / "headset-phone-stand.stl"

# new holder
BAND = 12.0          # band thickness (the frame has 20)
SLOT = 5.0           # slot width (the frame has 8)
TOP_HOLE = (-5.0, -19.0)  # triangle in the top of the holder: apex and base height
TOP_HOLE_R = 2.0     # its corner radius
SHIFT = 4.0          # holder moved forward (+X), so the rounded inner corner of the frame stays whole behind it
EDGE_R = 3.0         # rounding of the side edges
RIM_STEPS = 64       # layers that approximate the rounding of the holder (finer than the print layers)
FRAME_RIM_STEPS = 37 # same for the frame; a different count, so the layer planes of both never coincide
WEDGE_RIM_STEPS = 53 # and once more for the bottom of the wedge gap
CHAMFER_D = EDGE_R * (1 - np.cos(np.radians(45)))   # the rounding starts with a 45 degree slope at the bed
CORNER_R = 3.0       # fillet in the inner corners of the profile
LEAN = 0.354         # dx/dz of the phone rest, same as the original
HALF_WIDTH_80 = 47.377 # half width at z = -80, same as the frame, so the sides are flush
TAPER = 0.0875       # width change per mm of height, same as the frame
LEDGE = 19.0         # room for the phone between rest and lip
LIP = 5.75           # lip height above the ledge
SHEET = 2.8          # ledge thickness of the original holder
CABLE_HALF = 11.5    # half width of the cable passage
CABLE_TOP = -64.0

BASE_TOP = -90.0
LEAN_UPRIGHT = 0.1806   # dx/dz of the frame upright
SLOT_LEAN = 0.1818      # dx/dz of the slots in the upright (measured on the walls)


def rim_inset(d):
    """How far the outline of a rounded side edge is pulled in, d mm from the flat side.

    A quarter circle of radius EDGE_R, but its lowest part is replaced by the 45 degree
    tangent, so lying on that side the edge prints without supports.
    """
    if d < CHAMFER_D:
        return 2 * CHAMFER_D - d
    return EDGE_R - np.sqrt(EDGE_R ** 2 - (EDGE_R - d) ** 2)


def load_source():
    """Frame with the old holder, without the cable hole."""
    z = zipfile.ZipFile(SOURCE)
    ns = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"

    meshes = {}
    for o in ET.fromstring(z.read("3D/Objects/object_1.model")).iter(ns + "object"):
        v = [[float(e.get(k)) for k in "xyz"] for e in o.iter(ns + "vertex")]
        f = [[int(e.get(k)) for k in ("v1", "v2", "v3")] for e in o.iter(ns + "triangle")]
        meshes[o.get("id")] = trimesh.Trimesh(v, f)
    return max(meshes["1"].split(only_watertight=False), key=lambda p: len(p.faces))


def to_manifold(mesh):
    m = mf.Manifold(mf.Mesh(vert_properties=np.asarray(mesh.vertices, np.float32),
                            tri_verts=np.asarray(mesh.faces, np.uint32)))
    assert m.status() == mf.Error.NoError, m.status()
    return m


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)


def cross_section(shape):
    polys = getattr(shape, "geoms", [shape])
    rings = []
    for p in polys:
        rings.append(list(p.exterior.coords)[:-1])
        rings += [list(i.coords)[:-1] for i in p.interiors]
    return mf.CrossSection(rings, mf.FillRule.EvenOdd)


def prism_y(shape, y0, y1):
    """Extrude an (x, z) shape along Y from y0 to y1."""
    return cross_section(shape).extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def prism_x(shape, x0, x1):
    """Extrude a (y, z) shape along X from x0 to x1."""
    m = cross_section(shape).extrude(x1 - x0)
    return m.transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def arch():
    """Cable opening with a round top and straight sides down to the base."""
    full = box(-CABLE_HALF, BASE_TOP - 20, CABLE_HALF, CABLE_TOP).buffer(-6).buffer(6, quad_segs=24)
    return full.intersection(box(-60, BASE_TOP - 0.002, 60, 0))


def frame_rim(body):
    """Rebuild the frame with the same rounded side edges as the holder.

    The rounding of Helg's frame is a coarse, uneven mesh (some stretches start almost flat
    at the bed, others do not), so the slicer adds supports at some places of the outline
    only. The frame is a straight extrusion of one outline, so it is rebuilt from the
    outline taken 3.3 mm below the side face, with the rim profile of the holder (rim_inset).
    The slots keep their sharp edges. The old holder is not part of it, remove_old_holder
    only has to cut what is left of its braces.
    """
    w = 48.0
    flat = body.copy()                        # the frame with straight sides, only to read the outline
    v = flat.vertices.copy()
    v[:, 1] += np.sign(v[:, 1]) * (w - (HALF_WIDTH_80 - (v[:, 2] + 80) * TAPER))
    flat.vertices = v
    sec = flat.section(plane_origin=[0, w - EDGE_R - 0.3, 0], plane_normal=[0, 1, 0])
    rings = []
    for e in sec.entities:
        pts = sec.vertices[e.points][:, [0, 2]]
        if len(pts) >= 4:
            q = Polygon(pts)
            rings.append(q if q.is_valid else q.buffer(0))
    material = None
    for q in sorted(rings, key=lambda p: -p.area):
        material = q if material is None else (
            material.difference(q) if material.contains(q.representative_point()) else material.union(q))
    filled = unary_union([Polygon(g.exterior) for g in getattr(material, "geoms", [material])])

    dy = EDGE_R / FRAME_RIM_STEPS
    # the top of the rounding is so shallow that it would only leave a hairline step next to the
    # wall: the straight core simply goes on until the rim is 0.02 mm deep
    k0 = next(k for k in range(FRAME_RIM_STEPS) if rim_inset(EDGE_R - (k + 0.5) * dy) >= 0.02)
    y_core = w - EDGE_R + k0 * dy
    parts = [prism_y(material, -y_core, y_core)]
    for k in range(k0, FRAME_RIM_STEPS):
        layer = filled.buffer(-rim_inset(EDGE_R - (k + 0.5) * dy), quad_segs=24).intersection(material)
        y0 = w - EDGE_R + k * dy
        parts.append(prism_y(layer, y0 - 0.01, y0 + dy))       # overlaps the layer below, no shared faces
        parts.append(prism_y(layer, -y0 - dy, -y0 + 0.01))
    frame = mf.Manifold.batch_boolean(parts, mf.OpType.Add)
    t = to_trimesh(frame)
    u = t.vertices.copy()
    u[:, 1] -= np.sign(u[:, 1]) * (w - (HALF_WIDTH_80 - (u[:, 2] + 80) * TAPER))
    return trimesh.Trimesh(u, t.faces, process=False)


def remove_old_holder(body):
    # inner corner of the frame, taken from a section beside the old holder
    seg = trimesh.intersections.mesh_plane(body, [0, 1, 0], [0, 38.5, 0]).reshape(-1, 3)
    sel = (seg[:, 0] > -37) & (seg[:, 0] < -27) & (seg[:, 2] > BASE_TOP - 0.01) & (seg[:, 2] < -81)
    corner = sorted({(round(x, 3), round(z, 3)) for x, _, z in seg[sel]}, key=lambda p: p[1])
    upright = lambda z: -36.6 + (z + 81) * 0.1806 + 0.03
    cavity = Polygon([(65, BASE_TOP + 0.002), (corner[0][0], BASE_TOP + 0.002)]
                     + [(x + 0.03, z + 0.002) for x, z in corner[1:]]
                     + [(upright(-81), -81), (upright(5), 5), (65, 5)])
    base_slot = box(-35.5, -103.99, 5, -96.01)   # braces crossed the base slot
    m = to_manifold(body)
    m -= prism_y(cavity, -60, 60)
    m -= prism_y(base_slot, -60, 60)
    return m


def new_holder():
    rest = lambda z: 12.8 + LEAN * (-7.5 - z)    # phone side of the front leg
    back = lambda z: -2.8 - LEAN * (-7.5 - z)    # outer side of the back leg
    cos = 1 / np.hypot(1, LEAN)
    sin = LEAN * cos
    across = BAND / cos                          # band thickness measured along X
    # overlap into the base; deep enough that the flat side wall (which starts EDGE_R above
    # the lower end of the outline) reaches the flat side of the base, not hanging above its rounded edge
    low = BASE_TOP - 5.5

    # A-shaped frame with a round top
    c, r = np.array([5.0, -10.0]), 8.19
    arc = [(c[0] + r * np.cos(a), c[1] + r * np.sin(a))
           for a in np.linspace(np.arcsin(sin), np.pi - np.arcsin(sin), 40)]
    outer = Polygon([(back(low), low), (rest(low), low)] + arc)
    z_tip = -7.5 - (2 * across - 15.6) / (2 * LEAN)
    joint = BASE_TOP - 0.05   # a hair below the top of the base, so the rounding here stays hidden in it
    window = Polygon([(back(joint) + across, joint),
                      (rest(joint) - across, joint),
                      (5.0, z_tip)]).buffer(-6).buffer(6, quad_segs=24)

    # ledge with a rounded end, in coordinates along the ledge (u) and up (v)
    u_dir, v_dir = np.array([cos, sin]), np.array([-sin, cos])
    # raised so that the underside is where the original one was: room for the cable
    p = np.array([37.4, -77.0]) + (BAND - SHEET) * v_dir
    at = lambda u, v: tuple(p + u * u_dir + v * v_dir)
    lip_r = 2.75
    end = unary_union([
        Polygon([at(-10, 0), at(LEDGE - 0.5, 0), at(LEDGE - 0.5, -BAND), at(-10, -BAND)]),
        Point(at(LEDGE - 0.5, -BAND / 2)).buffer(BAND / 2, quad_segs=24),
        LineString([at(LEDGE + lip_r, -BAND / 2), at(LEDGE + lip_r, LIP - lip_r)])   # front face straight from the round end up to the lip
        .buffer(lip_r, quad_segs=24),
    ])

    # strip along the top of the base behind the back leg: the closing below then rounds the
    # corner between leg and base, and the side edge rounding runs on round that corner
    strip = box(back(BASE_TOP) - 8.0, low, back(BASE_TOP) + 2.0, joint)
    legs = unary_union([outer.difference(window), strip])
    legs = legs.buffer(6, quad_segs=24).buffer(-6, quad_segs=24)   # same radius as in front of the leg
    outline = unary_union([legs, end])
    outline = outline.buffer(CORNER_R, quad_segs=24).buffer(-CORNER_R, quad_segs=24)
    outline = outline.intersection(box(-100, low, 100, 100))
    # the front leg ends at the ledge, it does not reach the base
    below = Polygon([at(-25, -BAND), at(60, -BAND), at(60, -60), at(-25, -60)])
    outline = outline.difference(below)
    corner = Point(at(-BAND, -BAND)).buffer(9)
    rounded = outline.buffer(-5, quad_segs=24).buffer(5, quad_segs=24)
    outline = unary_union([outline.difference(corner), rounded.intersection(corner)])

    # extrude to a constant width with rounded side edges
    w = 48.0
    parts = [prism_y(outline, -(w - EDGE_R), w - EDGE_R)]
    steps = RIM_STEPS
    dy = EDGE_R / steps
    for k in range(steps):
        inset = rim_inset(EDGE_R - (k + 0.5) * dy)
        layer = outline.buffer(-inset, quad_segs=24)
        y0 = w - EDGE_R + k * dy
        parts.append(prism_y(layer, y0, y0 + dy))
        parts.append(prism_y(layer, -y0 - dy, -y0))
    holder = mf.Manifold.batch_boolean(parts, mf.OpType.Add)

    # taper the width like the frame
    t = to_trimesh(holder)
    v = t.vertices.copy()
    half = HALF_WIDTH_80 - (v[:, 2] + 80) * TAPER
    v[:, 1] -= np.sign(v[:, 1]) * (w - half)
    holder = to_manifold(trimesh.Trimesh(v, t.faces, process=False))

    # slots, same idea as in the frame
    def slot(a, b):
        return prism_y(LineString([a, b]).buffer(SLOT / 2, quad_segs=24), -60, 60)

    mid = across / 2
    holder -= slot((rest(-25) - mid, -25), (rest(-60) - mid, -60))
    holder -= slot((back(-25) + mid, -25), (back(-81) + mid, -81))
    holder -= slot(at(0, -BAND / 2), at(LEDGE - 2.5, -BAND / 2))
    # rounded triangle with sides parallel to the legs
    tip, foot = TOP_HOLE
    half = (tip - foot) * LEAN
    triangle = Polygon([(5.0, tip), (5.0 - half, foot), (5.0 + half, foot)])
    triangle = triangle.buffer(-TOP_HOLE_R).buffer(TOP_HOLE_R, quad_segs=24)
    holder -= prism_y(triangle, -60, 60)

    # cable passage through both legs and the ledge
    passage = box(-CABLE_HALF, BASE_TOP - 20, CABLE_HALF, CABLE_TOP).buffer(-6).buffer(6, quad_segs=24)
    holder -= prism_x(passage, -45, 0)
    # arched in the front leg only (behind the phone rest)
    behind = Polygon([(rest(-110) - 60, -110), (rest(-110) + 0.5, -110),
                      (rest(-40) + 0.5, -40), (rest(-40) - 60, -40)])
    holder -= prism_x(passage, 14, 75) ^ prism_y(behind, -60, 60)
    # straight through the ledge and the lip, with edges rounded like the outer sides
    ledge = Polygon([at(0.05, -30), at(40, -30), at(40, 10), at(0.05, 10)])
    holder -= prism_y(ledge, -CABLE_HALF - 0.02, CABLE_HALF + 0.02)
    for k in range(steps):
        inset = rim_inset((k + 0.5) * dy)
        if inset < 0.03:       # too thin to print, would only leave slivers
            continue
        # nested cuts (each reaches back into the open middle), so no two of
        # them meet face to face and leave paper-thin walls behind
        u0 = 0.3 + 0.02 * k
        rim = Polygon([at(u0, -30), at(40, -30), at(40, 10), at(u0, 10)])
        rim = rim.difference(outline.buffer(-inset, quad_segs=24))
        y0, y1 = CABLE_HALF - 0.5 - 0.002 * k, CABLE_HALF + (k + 1) * dy
        holder -= prism_y(rim, y0, y1)
        holder -= prism_y(rim, -y1, -y0)
    return holder.translate([SHIFT, 0, 0])


def back_hole():
    """Cable hole in the frame upright, shaped like the cutouts in the holder.

    It replaces the round hole of the original (a negative sphere in the 3MF).
    Sharp edges, like the openings in the holder legs.
    """
    return prism_x(arch(), -70, -27)


def clean_slot_ends(model):
    """Ends of the slots in the frame, redrawn as clean semicircles.

    The original mesh has them as coarse polygons with a small kink where the arc meets the
    straight wall. The end at the tip of the arm is clean and serves as the pattern (radius 4,
    slot 8 wide); the others are filled and cut again in the same way.
    """
    lean = SLOT_LEAN
    ends = [((-4.00, 100.00), (-1.0, 0.0)),         # arm slot, end towards the corner of the frame
            ((-15.71, 90.21), (lean, 1.0)),         # long slot in the upright, top
            ((-29.64, 13.59), (-lean, -1.0)),       # long slot in the upright, bottom
            ((-32.50, -2.13), (lean, 1.0)),         # short slot in the upright, top
            ]
    r = 4.0
    for c, a in ends:
        a = np.array(a) / np.hypot(*a)
        n = np.array([-a[1], a[0]])
        c = np.array(c)
        fill = Point(c).buffer(r + 1.3, quad_segs=32).intersection(
            Polygon([tuple(c + n * 20), tuple(c - n * 20), tuple(c - n * 20 + a * 20), tuple(c + n * 20 + a * 20)]))
        model = model + tapered_prism_y(fill) - prism_y(Point(c).buffer(r, quad_segs=32), -60, 60)
    # bottom of the short slot in the upright: it was a bulb ending 0.3 mm below the floor of the
    # cable tunnel; now the slot is lengthened so that its end lies fully under the tunnel floor
    c0, c1 = np.array((-47.80, -86.30)), np.array((-48.47, -90.00))
    up = np.array((SLOT_LEAN, 1.0)) / np.hypot(SLOT_LEAN, 1.0)
    top = c0 + up * 8.0          # the old bulb flared out above its centre too, redo the wall up to here
    fill = LineString([tuple(top), tuple(c1)]).buffer(r + 1.3, quad_segs=32)
    cut = LineString([tuple(top + up * 8.0), tuple(c1)]).buffer(r, quad_segs=32)   # reaches past the fill, so no plug is left
    model = model + tapered_prism_y(fill) - prism_y(cut, -60, 60)

    # left end of the slot in the base: the wall had a bump above the straight line
    fill = box(-46.0, -104.0, -32.0, -94.5)
    cut = unary_union([box(-39.1, -104.0, -28.0, -96.0), Point(-39.1, -100.0).buffer(r, quad_segs=32)])
    model = model + tapered_prism_y(fill) - prism_y(cut, -60, 60)
    return model


def wedge_bottom(model):
    """Bottom of the wedge gap between the frame upright and the back leg of the holder.

    Both walls run straight down and meet the top of the base in one circle that touches them
    (it is tangent to both lines, lowest point on the top of the base). The original frame wall
    bulged out 0.5 mm below the point where its own rounding starts, which showed as a kink at
    the touch point, so the corner is cut back to the straight line first. The rounded side
    edges then follow this opening: the rims of the frame and of the holder used to meet in
    a point below it, which showed as a step.
    """
    k1, x1 = 0.1818, -36.49          # upright inner face:   x = x1 + k1 (z + 80)
    k2, x2 = LEAN, -28.47 + SHIFT    # back face of the leg: x = x2 + k2 (z + 80), measured -24.47 at z=-80
    r = 5.40
    cz = BASE_TOP + r
    n1 = np.array((1.0, -k1)) / np.hypot(1.0, k1)       # unit normals pointing into the gap
    n2 = np.array((-1.0, k2)) / np.hypot(1.0, k2)
    # centre: distance r from both lines, lowest point on the top of the base
    def off(cx, k, x0):
        return (cx - (x0 + k * (cz + 80))) / np.hypot(1.0, k)
    lo, hi = -40.0, -20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if off(mid, k1, x1) - r < 0:
            lo = mid
        else:
            hi = mid
    c = np.array(((lo + hi) / 2, cz))
    t1 = c - n1 * r
    t2 = c - n2 * r
    top = -78.0
    eps = 0.01                       # a hair on the gap side, so the cut never lies on an existing face
    a = (x1 + eps + k1 * (top + 80), top)
    b = (x2 - eps + k2 * (top + 80), top)
    void = unary_union([Point(tuple(c)).buffer(r, quad_segs=48),
                        Polygon([(t1[0] + eps, t1[1]), a, b, (t2[0] - eps, t2[1]), tuple(c)])])
    model = model - prism_y(void, -60, 60)

    w = 48.0
    dy = EDGE_R / WEDGE_RIM_STEPS
    cuts = []
    for k in range(WEDGE_RIM_STEPS):
        inset = rim_inset(EDGE_R - (k + 0.5) * dy)
        if inset < 0.03:
            continue
        rim = void.buffer(inset, quad_segs=48)
        y0 = w - EDGE_R + k * dy
        cuts.append(prism_y(rim, y0, 70))       # nested: every layer reaches out past the side
        cuts.append(prism_y(rim, -70, -y0))
    t = to_trimesh(mf.Manifold.batch_boolean(cuts, mf.OpType.Add))
    v = t.vertices.copy()
    v[:, 1] -= np.sign(v[:, 1]) * (w - (HALF_WIDTH_80 - (v[:, 2] + 80) * TAPER))
    return model - to_manifold(trimesh.Trimesh(v, t.faces, process=False))


def tapered_prism_y(shape):
    """Prism through the whole width of the frame, ending exactly on its tapered sides."""
    w = 40.0
    m = to_trimesh(prism_y(shape, -w, w))
    v = m.vertices.copy()
    half = HALF_WIDTH_80 - (v[:, 2] + 80) * TAPER - 0.01     # a hair inside, no coplanar faces
    v[:, 1] -= np.sign(v[:, 1]) * (w - half)
    return to_manifold(trimesh.Trimesh(v, m.faces, process=False))


def main():
    body = load_source()
    # the slot ends are redrawn first: their fills would otherwise close the cable tunnel again
    model = clean_slot_ends(remove_old_holder(frame_rim(body)))
    model = model - back_hole() + new_holder()
    model = wedge_bottom(model)

    pieces = sorted(model.decompose(), key=lambda m: -abs(m.volume()))
    print("pieces:", len(pieces), [round(m.volume(), 2) for m in pieces[:8]])
    # drop sliver triangles, they would open the mesh when STL merges close vertices
    mesh = to_trimesh(pieces[0].simplify(0.005))
    OUTPUT.parent.mkdir(exist_ok=True)
    mesh.export(OUTPUT)
    print("watertight:", mesh.is_watertight)
    print("bounds:", np.round(mesh.bounds, 2).tolist())
    print("volume cm3:", round(mesh.volume / 1000, 1))


if __name__ == "__main__":
    main()
