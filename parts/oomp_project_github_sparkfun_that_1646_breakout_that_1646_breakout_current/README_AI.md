<!-- oomp:reference:start -->
# THAT 1646 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_that_1646_breakout_that_1646_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_that_1646_breakout_that_1646_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6bd4b06be38f2aaeaa91d1cebec29104f69a9431b00a142e91121df94b1e580f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 49 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_that_1646_breakout_that_1646_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | Driver input | Pin 4 feeds IC1 IN. Pins 1 to 3 are GND, VNEG and VCC. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B7) | Sleeve return | J6 EARTH uses GND-ISO. JP1 can tie this to circuit ground. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B8) | Ring output | J6 RING receives one balanced leg through L1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B9) | Ring normal | J6 RING-NORM contact. Jack state determines the connection. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B10) | Sleeve return | J6 EARTH uses GND-ISO. JP1 can tie this to circuit ground. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B11) | Earth normal | J6 EARTH-NORM contact. Jack state determines the connection. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | Tip output | J6 TIP receives one balanced leg through L2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B13) | Tip normal | J6 TIP-NORM contact. Jack state determines the connection. |
<!-- catalogue-blocks:end -->
