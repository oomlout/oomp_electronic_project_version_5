<!-- oomp:reference:start -->
# sparkfun nrf52832 breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5c1c602430d2a45561bc5a5e89d0113cb6e54d84bcdb035a2b96e1df4d6cdf27`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_bluetooth_sparkfun` · proposed · machine · 178 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | Connect external digital inputs or outputs · Exposes GND, P26, P27 · connects to U2 NRF52832 |
| [J2](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | Connect external digital inputs or outputs · Exposes P09, P10 · connects to U2 NRF52832 |
| [J3](oomp_normalized/presentation/functional_blocks.html#B15) | Digital I/O | Connect external digital inputs or outputs · Exposes GND, P16, P17, P18, P19, P20, P22 and more · connects to U2 NRF52832 / J5 CORTEX_DEBUGPTH |
| [J4](oomp_normalized/presentation/functional_blocks.html#B16) | Digital I/O | Connect external digital inputs or outputs · Exposes GND, P00, P01, P02, P03, P04, P05 and more · connects to U2 NRF52832 / JP4 XL1 |
<!-- catalogue-blocks:end -->
