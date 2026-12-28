"""Place the 3D model of the link board in the axes of HEMY v2.1: linkboard.step -> linkboard-in-mount.step.
Run by export.sh with FreeCAD without a window. Adds what KiCad does not draw: the socket soldered on H1 of the main board, the loose header between the two
sockets. The spacers C23, their screws S17 and the main board belong to the model of the mount."""
import os, sys
import Part, FreeCAD as App
V = App.Vector; HERE = os.path.dirname(os.path.abspath(__file__))
XB = 45.9                                              # back face of the board: front face of the main board (x 56.9) - 11 of the spacers
M = App.Matrix(0, 0, -1, XB, -1, 0, 0, 45.0, 0, 1, 0, 57.0, 0, 0, 0, 1)      # KiCad: x to -y, y to z, z to -x, from the corner (y 45, z 57)


def added():
    box = lambda x0, x1, y0, y1, z0, z1: Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0)); yc, zc = -3.255, 108.355
    A = [("socket on H1 of the main board", box(52.6, 56.9, yc - 2.54, yc + 2.54, zc - 1.7, zc + 1.7)), ("loose header, plastic", box(50.2, 51.2, yc - 2.54, yc + 2.54, zc - 1.7, zc + 1.7))]
    for i in range(4):
        for z in (107.72, 108.99):
            y = -1.35 - 1.27 * i; A.append(("pin", box(47.9, 50.2, y - .2, y + .2, z - .2, z + .2).fuse(box(51.2, 55.1, y - .2, y + .2, z - .2, z + .2)).fuse(box(50.2, 51.2, y - .2, y + .2, z - .2, z + .2)).removeSplitter()))
    return A


def board(path=os.path.join(HERE, "linkboard.step")):
    s = Part.Shape(); s.read(path); assert M.determinant() > 0.999
    return s.transformed(M, True) if hasattr(s, "transformed") else s.transformGeometry(M)


if os.environ.get("STEP_OUT"):
    s = board(); c = Part.makeCompound(list(s.Solids) + [q for _, q in added()]); assert all(q.isValid() for q in c.Solids)
    c.exportStep(os.environ["STEP_OUT"]); b = c.BoundBox; print(f"in the mount: {len(c.Solids)} solids, x {b.XMin:.1f}..{b.XMax:.1f}, y {b.YMin:.1f}..{b.YMax:.1f}, z {b.ZMin:.1f}..{b.ZMax:.1f}"); sys.stdout.flush(); os._exit(0)
