# Sculta in one page (metres, Z up, degrees for rot, radians for sin/cos)
One statement per line: `name = shape | op | op`. A line may continue inside brackets or start with `|`. `#` comment. Names starting `_` are helpers and are not exported; every other name is an object in the GLB. `def f(a,b=1) = expr` makes a macro (one expression). Lists `[expr for i in range(n) if cond]`, `[expr for (x,y,k) in [(..),(..)]]`, `list + list`, `list[i]`, `len`, `sum`. `a if cond else b`, and, or, not. Maths: + - * / // % pow sqrt sin cos tan atan2 abs min max clamp floor round pi, `rand(i,seed)` 0..1 (i a whole number).
Not Python: no `in` test, enumerate, zip, int(), f-strings or `a,b = 1,2`; a comparison is not a number, so write `(1 if k==6 else 0)+k%2`, never `(k==6)+k%2`. Quote axes: `axis="z"`.
Shapes, centred on the origin unless at= is given (at= one point or a list): `box(sx,sy,sz,at=)` `cyl(r,h,segs=32,axis="z",at=)` `cone(r0,r1,h,segs=)` `sphere(r,segs=,rings=)` `icosphere(r,2)` `torus(R,r,segs=,rings=)` `pipe(ro,ri,h)` `revolve([(r,z),..],segs=)` (lathe; the outline must never cross or touch itself, keep walls 4 mm or thicker; repeat first point for a hollow ring) `extrude2d([(x,y),..],z0,z1,holes=[[..]])` `loft([(z,[(x,y),..]),..])` (same point count each level) `tube([(x,y,z),..],r=)` (one radius) `sweep(profile2d,path3d,scale_end=1)` `bezier([(x,y,z),..],segs=)` gives a path. 2D: `rect2d(w,h,r=)` `circle2d(r)` `ellipse2d(rx,ry)`, `| fillet2d(r)`.
Ops: `move(x,y,z)` `rot(rx,ry,rz)` `scale(sx,sy,sz)` `bevel(all,w,segs=1)` (also vertical, top_rim) `cut(b)` `add(b)` `intersect(b)` `mirror(x)` `radial(n,r=,axis="z")` `solidify(t)` `subsurf(1)` `deform("bend",axis="z",angle=20)` `deform("noise",amount=.01,scale=20,octaves=2,seed=1)` `smooth(40)` `flat()`. Order counts: rot before move.
A list of shapes with a pipe after it is one shape: `[a,b] | mat(..)`; a bare list is not exported. Different materials in one object: give each its mat first, then `add`, or use separate objects.
Many copies: `inst(_proto, at=[(x,y,z),..], rot=[(0,0,a),..], scale=[(sx,sy,sz),..], name="books_a")`, not a macro per copy.
Material: `| mat("oak",color=(r,g,b),metallic=0,roughness=.6,emissive=(r,g,b),emissive_strength=2,alpha=1)`; colours as seen on screen. No textures: show wood, stone and cloth by shape and by several close tones.
Limits for the WHOLE room: 2,048 macro calls (a macro in a loop counts each time), 512 items per list, 8,192 loop steps, 200,000 faces per object.

Useful helpers:
```
def rb(sx,sy,sz,x,y,z,b=0.006) = box(sx,sy,sz) | bevel(all,b,segs=1) | move(x,y,z)
def xz(p,y0,y1) = extrude2d(p,-y1,-y0) | rot(90,0,0)     # outline in X,Z pushed along Y
def yz(p,x0,x1) = extrude2d(p,x0,x1) | rot(90,0,90)      # outline in Y,Z pushed along X
def oak(p) = p | mat("oak",color=(.52,.33,.18),roughness=.55)
island_top = oak(rb(1.6,.8,.06,0,-.2,.87))
_leg = box(.07,.07,.85) | bevel(vertical,.01)
island_legs = oak([_leg | move(x,y,.425) for (x,y) in [(-.72,-.52),(.72,-.52),(-.72,.12),(.72,.12)]])
```

Written for Sculta 0.5.0. Check the official guide in the package when you use another version.
