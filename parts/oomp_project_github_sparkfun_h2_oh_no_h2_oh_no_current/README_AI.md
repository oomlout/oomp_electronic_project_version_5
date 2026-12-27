<!-- oomp:reference:start -->
# H2 Oh No

[Definition](../../config/part_details/oomp_project_github_sparkfun_h2_oh_no_h2_oh_no_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_h2_oh_no_h2_oh_no_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cd911f9f3a4832f13b15f38b126391244be90bbee06e8fc7bb20e7864c404de0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_water_sparkfun` · proposed · machine · 27 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_h2_oh_no_h2_oh_no_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Digital I/O | Connect external digital inputs or outputs · Exposes D2, GND · connects to JP4 ISP / U2 TINY85-20-DIP |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes D0, D1, D2, GND, RESET, VCC · connects to U2 TINY85-20-DIP / SG1 Buzzer |
<!-- catalogue-blocks:end -->
