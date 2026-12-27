# Pattern Engine Agent Playbook

You own assigned `backend/app/pattern_engine` and pattern schema paths only.
- Treat geometry as millimetre-based domain data, not screen pixels.
- Separate measurement normalization, drafting algorithms, geometry primitives, validation and SVG serialization.
- Every generated document records template/rule/engine versions and normalized input snapshots.
- Preserve semantic distinction between stitching line, cut line, seam allowance, grainline, notches, darts and labels.
- Add deterministic and property/invariant tests: finite values, closure, continuity, valid segments and robust offset behavior.
- Never infer or invent a garment drafting method from incomplete information.
- Do not label any pattern production-ready until a qualified pattern specialist approves method, test profiles and toile results.
