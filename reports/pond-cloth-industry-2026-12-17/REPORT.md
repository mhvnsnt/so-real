# Pond cloth v6 industry layers — 2026-12-17
Audit: AUDIT.md (ranked gaps, multiple industry levels).
Implemented highest gap on v4 base: strain limiting cap 1.30 (fabric
edges+stitches, 8 iter x2/substep), triangle area constraint 18,140
garment tris (0.45-1.85 rest area), long-range attachments (geodesic
to anchor x1.45+20mm, Chaos/Jolt method). Same beats/camera/bob as v4.
Video pond-cloth-industry.mp4 19.3s 540x960 sha256 0aa08e97...
Strain p99: rest 1.24-1.30, peak pulls 1.41-1.53 (v4-era pulls
2.38 p99, max 19.96 on tiny edges; v6 max 1.32 at rest/snap, 2.4-3.2
tiny-edge spikes at peak). V6 corrections: strain 18.3M, area 2.26M,
LRA 1.18M. Tear stitches held 9/9 again.
Defects plain (eye-checked contact sheet): panel bottom bunches into
knot after pull, holes still visible in panel at hard pull final beat,
cups bunch at peak, T-pose, grab ring, low-res upscale. Strain cap
stopped rubber/hole stretching but excess fabric now bunches; next
ranked fixes are pattern/sewing authoring + dense stitch mesh +
remeshing (AUDIT.md gaps 2-3), not more hand tuning.
