<!-- oomp:reference:start -->
# SAMD21 Pro RF

[Definition](../../config/part_details/oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `68fc66a576e868e6b1c9d61998fb5feeae7d8d3a02cfb66cc712a0f4addb70ed`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wireless_sparkfun` · proposed · machine · 229 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B29) | SWD data | SWDIO connects to U4. The matching clock is on J14. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B30) | SWD clock | SWDCLK connects to U4. The matching data contact is J10. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B31) | Radio feed | ANT reaches U3 and J13. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B32) | USB rail | V_USB and ground reach J1 and U1. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B33) | SPI and analog | MISO, MOSI and SCK reach U4 with A0 to A4 and ground. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B34) | Ground row | Every contact returns to ground. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B35) | Serial and I/O | RXI, TXO, reset, D2 to D5 and D9 with 3.3V and RAW. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B36) | Ground row | Every contact returns to ground. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B37) | External on/off | VIN and the S1 output are exposed for an external switch. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B38) | Battery rail | V_BATT and ground share J12 and the U1 charger. |
<!-- catalogue-blocks:end -->
