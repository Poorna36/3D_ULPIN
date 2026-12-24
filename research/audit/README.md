# Audit of our own project

18 findings, each with a check that runs the real code. On `pro1` (commit `b1cea38`) **all 18 fail**; the output is in
[`results_pro1.json`](results_pro1.json). The `backtobasics` branch must make them pass.

```bash
python research/audit/run.py                 # all checks, on this checkout
python research/audit/run.py A4 A5           # only some
python research/audit/run.py --root ../other # another checkout, old or new layout
```

It needs the project's Python environment. Databases stay in memory, so nothing is written to a registry.

| # | Finding on `pro1` | Why it matters |
|---|---|---|
| A1 | A single point sent to `/allocate` gets an ID for a made-up 10 x 10 x 3 m box | The registry can hold property that does not exist |
| A2 | `/validate` never runs T2 or T3, does not say so, and passes T4 when there are no rights. A flat overlapping its neighbour by half passes | The "vacuous pass" described by Meliana & Hajji (2026) |
| A3 | `/cover` always says PASS, unsigned records are signed "SYS_ADMIN", `/verify` confidence is a constant | Made-up assurance |
| A4 | 3 missing floors are not reported; a 0.6 m height offset gives 10 failures | T3 misses real problems and invents others |
| A5 | 2 extra floors are not reported by H2 | Extra floors are the main thing H2 is for |
| A6 | Two unlabelled flats become one, with 0.95 confidence. The optimiser is imported but never called | H3 does not do what the docs say |
| A7 | 50 examiner decisions leave the H4 model unchanged | "Active learning" does not learn |
| A8 | The natural key changes with the triangulation and ignores location | Anyone recomputing it can get a different key; two cities can share one |
| A9 | The spatial address returns 100 of 2,688 cells without saying so | Spatial queries can miss objects |
| A10 | The interior point of an L-shaped flat lies outside it | The locator points at a neighbour |
| A11 | The docs claim 100% detection of swapped characters; 72 of 45,360 are missed (99.84% caught) | A false claim that is easy to disprove |
| A12 | A "0.10 m" height defect moves the top floor 2.25 m; one defect type has no generator but is reported as 100% detected | The published detection rates mean nothing |
| A13 | "10^7 allocations" and "42 ms at 10^6 objects" have no benchmark in the repository | Unsupported claims |
| A14 | The CityJSON export has no geometry; a room without a shape becomes 100 m2 | Exports are not usable; imports invent data |
| A15 | Bengaluru is placed in UTM zone 44N (it is 43N); only northern legacy zones are listed | Errors of kilometres if used |
| A16 | Cites a repealed Karnataka Act; tunnel and airspace bases are marked as enacted | See `../legal/statutes.md` |
| A17 | Two real, named buildings carry violations with no source; 188 IDs marked "verified"; made-up examiner IDs | Could harm real owners and the project's credibility |
| A18 | 7 hand-drawn files are labelled REAL | Breaks the project's own provenance rule |
