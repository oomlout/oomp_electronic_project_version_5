<!-- oomp:reference:start -->
# n RF9160 Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1920ea808bef90b03cba5337026bc65fcf2b2de7a599cec8c7c7eb754fa71e23`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_cellular_sparkfun` · proposed · machine · 421 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B5) | Thing Plus controls | D2 to D8 and the SDA/SCL pair reach U1. J10 shares the bus. Check EN, VBAT and VCC_5V0. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B53) | Thing Plus signals | A0 through A5, SCK, COPI, CIPO, RX and TX reach U1. Check MODE/WAKE, reset and NRF_PS_EN. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B54) | SWD debug | SWCLK and SWDIO reach U1 alongside 3.3V and ground. |
<!-- catalogue-blocks:end -->
