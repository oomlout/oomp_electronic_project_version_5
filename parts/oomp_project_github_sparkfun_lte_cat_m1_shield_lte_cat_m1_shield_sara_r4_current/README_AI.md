<!-- oomp:reference:start -->
# lte cat m1 shield sara r4

[Definition](../../config/part_details/oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f27ea540472ea78eff9b8337a9a70e7321a02fab6f724661de128e5ba79ce851`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_cellular_sparkfun` · proposed · machine · 334 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B3) | I2C taps | SCL-QWIIC and SDA-QWIIC join J3 and U4. The pair omits power and ground. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B35) | Host serial | RX-ARDUINO and TX-ARDUINO join S1 and U1. Check IOREF before connecting. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B36) | Modem GPIO | GPIO3-QWIIC reaches U1 for translation to GPIO3-CELL. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B37) | Battery access | V_BATT and ground parallel J2 and the U3 charge path. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B38) | Modem handshakes | DCD, DSR and RTS reach U6. Check JP4 to ground. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B39) | Modem handshakes | CTS, DTR and RI reach U6. Check JP5 to ground. |
| [B1](oomp_normalized/presentation/functional_blocks.html#B40) | Uno modem shield | S1 selects hard or soft serial to U1. JP2 and JP3 couple D5/D6 to power and reset. Verify JP1 IOREF. |
<!-- catalogue-blocks:end -->
