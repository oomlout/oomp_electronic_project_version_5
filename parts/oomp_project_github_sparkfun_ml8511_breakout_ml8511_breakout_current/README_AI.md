<!-- oomp:reference:start -->
# ML8511 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_ml8511_breakout_ml8511_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ml8511_breakout_ml8511_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `08d42e4c1b18bc804003068da151d4fd56daeff75b381af94c1cb19d890ac19c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 15 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ml8511_breakout_ml8511_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B2) | UV output and enable | Pins 1–4 expose 3.3V, GND, U1 OUT and ENABLE with R1 to 3.3V. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.4 | ENABLE | U1.4 (EN) | R1 10K to 3.3V | 21.85 |
| JP2.3 | OUT | U1.8 (OUT) | — | 8.12 |
<!-- catalogue-blocks:end -->
