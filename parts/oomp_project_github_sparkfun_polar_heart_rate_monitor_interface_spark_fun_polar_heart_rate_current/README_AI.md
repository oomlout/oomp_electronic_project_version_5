<!-- oomp:reference:start -->
# Spark Fun Polar Heart Rate

[Definition](../../config/part_details/oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `613886093d7a1884cda230e95053dc02db281bb188f806f126550a974c7b9466`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_uart_sparkfun` · proposed · machine · 137 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | PIC serial interface | RX shares PIC TX and FT232 RXD. TX reaches PIC RX and can link to USB-TX through SJ1. Pins 1 and 2 carry 5V and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | PIC analog and digital access | AN0 through AN3 reach U2 RA0 through RA3. P0 and P1 reach RC0 and RC1. Pins 7 through 9 carry 3.3V, 5V and GND. |
| [U10](oomp_normalized/presentation/functional_blocks.html#B12) | PIC programming | PGC, PGD and VPP reach U2 and share the PGC and PGD lines with SJ8 and SJ9. Pins 4 and 5 carry GND and 5V. PGM is unassigned. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.4 | RX | U2.17 (TX/RC6/SCL), U3.5 (RXD) | — | 53.56 |
| JP2.3 | TX | SJ1.2, U2.18 (RX/RC7/SDA) | — | 60.78 |
| JP3.1 | AN0 | U2.2 (RA0/AN0) | — | 14.45 |
| JP3.2 | AN1 | U2.3 (RA1/AN1) | — | 13.92 |
| JP3.3 | AN2 | U2.4 (RA2/AN2) | — | 13.40 |
| JP3.4 | AN3 | U2.5 (RA3/AN3) | — | 12.87 |
| JP3.5 | P0 | U2.11 (RC0) | — | 14.98 |
| JP3.6 | P1 | U2.12 (RC1) | — | 14.45 |
| U10.2 | PGC | SJ8.2, U2.27 (RB6/PGC) | — | 20.69 |
| U10.3 | PGD | SJ9.2, U2.28 (RB7/PGD) | — | 24.93 |
| U10.6 | VPP | U2.1 (MCLR/VPP) | R6 10K to 5V | 9.72 |
<!-- catalogue-blocks:end -->
