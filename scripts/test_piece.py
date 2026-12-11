"""Cut a small test piece out of the finished model.

Keeps the whole phone holder, the base, the wedge gap and the lower part of the
frame upright (everything below Z_CUT) and only the half of the width with
y > 0. It prints on its tapered outer side, with the flat cut face on top, so
it is a quick check of the holder, the slots, the rounded edges and the fit of
the phone before the full print.

Run build.py first, then this script. Output: output/test-piece-holder-half.stl
"""
from pathlib import Path

import trimesh

ROOT = Path(__file__).resolve().parent.parent
Z_CUT = 2.0  # the holder reaches z = -1.8, so everything of it stays

model = trimesh.load_mesh(ROOT / "output" / "headset-phone-stand.stl")
piece = model.slice_plane([0, 0, Z_CUT], [0, 0, -1], cap=True)
piece = piece.slice_plane([0, 0, 0], [0, 1, 0], cap=True)
piece.merge_vertices()

out = ROOT / "output" / "test-piece-holder-half.stl"
piece.export(out)
print("saved", out.name)
print("watertight", piece.is_watertight, "bodies", len(piece.split(only_watertight=False)))
print("extents", [round(float(x), 1) for x in piece.extents], "volume cm3", round(piece.volume / 1000, 1))
