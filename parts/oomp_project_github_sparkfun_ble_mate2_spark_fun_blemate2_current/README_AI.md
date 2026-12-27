<!-- oomp:reference:start -->
# Spark Fun BLEMate2

[Definition](../../config/part_details/oomp_project_github_sparkfun_ble_mate2_spark_fun_blemate2_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ble_mate2_spark_fun_blemate2_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cafd737d2212bdbe00298904aab6ceee202eaf91724368ea3f1203e69266a50b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_uart_sparkfun` · proposed · machine · 107 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ble_mate2_spark_fun_blemate2_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | FTDI radio serial | RXI and TXO accompany CTS, DTR, VIN and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Serial access | RXI and TXO reach the module through R1 and Q1. Check CTS and DTR. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Module I/O | AIO0–2, PIO3/4/8 and WAKE reach U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | PIO2, PIO5–7 and PIO9–11 reach U1. |
<!-- catalogue-blocks:end -->
