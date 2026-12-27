# Wave H · 67 complete sensor assignments

[Coverage](../coverage/H.json) · [First 45](H-early.md) · [Last 22](H-late.md) · [Visual review](H-visual.md) · [Five accelerometers](H-axes.md) · [Contact sheet](../contacts/H01.png)

The 42 Eagle and 25 KiCad projects took 13.9 minutes against 12–20 forecast. The latest stages used 76.2 seconds and 17.49 MB, below the 24–34 MB estimate. H03 had the highest summed stage time at 19.3 seconds. Two strict Eagle repairs, one reference alias and a pinless lens eliminated all four initial diagnostics. We expected 5–12 outstanding holds. Every board passed for documented CAD scope, including the difficult MAX31850. Its jumper continuity remains unverified. The independent reviewers checked 2,439 terminals, 358 blocks and 2,698 pad centres. There were 576 matches, 19 candidates and 139 unknowns. The accepted designs included 266 new and 92 reused occurrences (25.7% against 10–25% forecast).

The visual review took 497 seconds including waits. All 87 pages across five sheets were inspected and all eight flagged examples passed retest. The checks covered 2,234 links, 105 headers, 252 signal rows, every hover, both overlays and the original ten. The G branch writer needed 27 seconds on the main H checkpoint, then 6 seconds on the warm single repair. Workload and cache differences still prevent a direct comparison.

## Improvements retained

1. Added signal tables and independent checks of every endpoint, branch and whole-net length. The ADXL335 boards preserve different header orders. HX711 PD_SCK and DOUT alone do not establish SPI. G's physical checks isolated K2 as a pinless lens by UUID and four non-electrical mounts. The same check passed on both older K5 projects. Standoffs are excluded even with connector-like values. Existing R partials without terminal or placement evidence do not qualify for these fixes.
2. Changed the allocation check to compare components, ordered roles, pin names, units, named nets and circuits independently of commentary. Fourteen MQ examples reuse 8a0ace and ff6864 reuses 43ba0d. All 59 links resolve. A changed pin name fails. Earlier G families with a separately scoped ID remain candidates for an explicit comparison at M.
3. The PDF renderer preserves polarity and ranges. For b77209 the printed warning explains the four geometric bridges without merging the schematic nets. N$3 through N$5 have no contact references. The A0 trace reaches the fourth GND pad as well. The electrical receipt retains the geometry. The guide now calls for both checks. Targeted tests and the original ten passed.

## Wave I

Start I01 with 2a57cf, d66589 and 6cb421. Two electrical reviewers split I01–06 and I07–12, with a visual reviewer and the lead. Expect 22–36 minutes, 60–90 MB, 15–30% reuse and 12–30 holds. Verify audio channel and supply direction, matrix dimensions, display pin maps, daisy chains and the motor output path. Treat sensor titles in the output queue on their actual merits. Check each affected family for clipped or incorrect labels, plus regressions, route evidence, MCP, links and hovers.