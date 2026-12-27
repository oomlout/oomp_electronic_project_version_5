<!-- oomp:reference:start -->
# ADXL335 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e298a2af524f4e7d9e25f5ceb5e9f5a764af2dda66975d66bc670976f613b35f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 24 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SL1](oomp_normalized/presentation/functional_blocks.html#B2) | Acceleration and self-test | Pins 1–6 carry ST, ZOUT, YOUT, XOUT, GND and VCC. Each axis has its own 100 nF shunt capacitor. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| SL1.1 | ST | U$4.2 (ST) | — | 20.49 |
| SL1.4 | XOUT | U$4.12 (XOUT) | C4 0.1uF to GND | 6.83 |
| SL1.3 | YOUT | U$4.10 (YOUT) | C3 0.1uF to GND | 6.92 |
| SL1.2 | ZOUT | U$4.8 (ZOUT) | C1 0.1uF to GND | 10.97 |
<!-- catalogue-blocks:end -->
