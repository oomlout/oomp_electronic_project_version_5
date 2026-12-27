<!-- oomp:reference:start -->
# THAT 1206 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_that_1206_breakout_that_1206_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_that_1206_breakout_that_1206_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a02866520e71f816504e63f0a7bf192cc9743d838496f186e2e3e313c3666956`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 55 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_that_1206_breakout_that_1206_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B5) | Receiver output | RCV comes from IC1 OUT. VCC, VNEG and GND supply the receiver. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B6) | Sleeve return | J1 EARTH uses GND-ISO. JP1 can tie it to GND. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B7) | Ring input | RING reaches IC1 IN- via R1. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B8) | Ring normal | J1 RING-NORM contact depends on jack state. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B9) | Sleeve return | J1 EARTH uses GND-ISO. JP1 can tie it to GND. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B10) | Earth normal | J1 EARTH-NORM contact depends on jack state. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B11) | Tip input | TIP reaches IC1 IN+ via R2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B12) | Tip normal | J1 TIP-NORM contact depends on jack state. |
<!-- catalogue-blocks:end -->
