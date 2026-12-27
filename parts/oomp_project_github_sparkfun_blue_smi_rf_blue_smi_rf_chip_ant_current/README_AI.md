<!-- oomp:reference:start -->
# Blue SMi RF Chip Ant

[Definition](../../config/part_details/oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b84b7af11a83a185aef1f3c1e9e4a90e90c1e5ff7900b69a902cb6cf7e76ed33`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_uart_sparkfun` · proposed · machine · 81 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | PIO4 reaches U1 and R9. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Serial access | RX_5V and CTS_5V use R5 and R2. TX_5V and RTS_5V cross Q1 and Q2. |
<!-- catalogue-blocks:end -->
