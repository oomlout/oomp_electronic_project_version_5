<!-- oomp:reference:start -->
# Sensor Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_sensor_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_sensor_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ffbd35cab5e63e2ff1d399fb6f1f899df92fc2b99ab03139b1df0127dc4d2d9c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 75 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_sensor_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Button signal | Single contact at S1 and R1. The button section is electrically separate from the other seven. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Flex signal | Single contact at JP17 pin 2 and R2. The flex section is electrically separate from the other seven. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Force signal | Single contact at JP18 pin 2 and R3. The force section is electrically separate from the other seven. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Reed signal | Single contact at S2 and R4. The reed section is electrically separate from the other seven. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | Temperature signal | Single contact at TMP36 VOUT. The temperature section is electrically separate from the other seven. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Light signal | Single contact at photocell R7 and R5. The light section is electrically separate from the other seven. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | Knock signal | Single contact at JP19 pin 2 and R6. The knock section is electrically separate from the other seven. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | Gas signal | Single contact at U2 A1. The gas section is electrically separate from the other seven. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B17) | Flex element | Pins 1 and 2 reach JP10 pin 4 and JP2 at R2, respectively. The external element is unspecified. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B18) | Force element | Pins 1 and 2 reach JP11 pin 4 and JP3 at R3, respectively. The external element is unspecified. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B19) | Knock element | Pins 1 and 2 reach JP15 pins 2/3 and JP7 across R6, respectively. The external element is unspecified. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B20) | Flex connections | Pins 2/3 share a node. That pair and pin 4 reach R2 and JP17 pin 1, respectively. Pin 1 is unassigned. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B21) | Force connections | Pins 2/3 share a node. That pair and pin 4 reach R3 and JP18 pin 1, respectively. Pin 1 is unassigned. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B22) | Reed connections | Pins 2/3 share a node. That pair and pin 4 reach R4 and S2, respectively. Pin 1 is unassigned. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B23) | Temperature connections | Pins 2/3 share a node. That pair and pin 4 reach U1 GND and VCC, respectively. Pin 1 is unassigned. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B24) | Light connections | Pins 2/3 share a node. That pair and pin 4 reach R5 and R7, respectively. Pin 1 is unassigned. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B25) | Knock connections | Pins 2/3 join JP19 pin 1 and R6. Pins 1 and 4 are unassigned. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B26) | Gas connections | Pins 2/3 share a node. That pair and pin 4 reach U2 HA and the B1/B2/HB group, respectively. Pin 1 is unassigned. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B27) | Button connections | Pins 2/3 share a node. That pair and pin 4 reach R1 and S1, respectively. Pin 1 is unassigned. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.1 | 2_1_N$1 | S1.1 | R1 10k to 2_1_N$2 | 23.47 |
| JP2.1 | 2_2_N$1 | JP17.2 | R2 10K to 2_2_N$2 | 11.01 |
| JP3.1 | 2_3_N$1 | JP18.2 | R3 10K to 2_3_N$2 | 11.01 |
| JP4.1 | 2_6_N$1 | S2.P$1 (1) | R4 10K to 2_6_N$2 | 15.47 |
| JP5.1 | 2_7_N$1 | U1.2 (VOUT) | — | 14.76 |
| JP6.1 | 2_5_N$1 | — | R5 10K to 2_5_N$2, R7 PHOTOCELLPTH to 2_5_N$3 | 10.75 |
| JP7.1 | 2_4_N$1 | JP19.2 | R6 1M to 2_4_N$2 | 10.99 |
| JP8.1 | 1_N$1 | U2.A1 | — | 11.34 |
| JP17.2 | 2_2_N$1 | JP2.1 | R2 10K to 2_2_N$2 | 11.01 |
| JP17.1 | 2_2_N$3 | JP10.4 | — | 13.23 |
| JP18.2 | 2_3_N$1 | JP3.1 | R3 10K to 2_3_N$2 | 11.01 |
| JP18.1 | 2_3_N$3 | JP11.4 | — | 12.99 |
| JP19.2 | 2_4_N$1 | JP7.1 | R6 1M to 2_4_N$2 | 10.99 |
| JP19.1 | 2_4_N$2 | JP15.2, JP15.3 | R6 1M to 2_4_N$1 | 12.48 |
| JP10.2 | 2_2_N$2 | — | R2 10K to 2_2_N$1 | 7.95 |
| JP10.3 | 2_2_N$2 | — | R2 10K to 2_2_N$1 | 7.95 |
| JP10.4 | 2_2_N$3 | JP17.1 | — | 13.23 |
| JP11.2 | 2_3_N$2 | — | R3 10K to 2_3_N$1 | 7.95 |
| JP11.3 | 2_3_N$2 | — | R3 10K to 2_3_N$1 | 7.95 |
| JP11.4 | 2_3_N$3 | JP18.1 | — | 12.99 |
| JP12.2 | 2_6_N$2 | — | R4 10K to 2_6_N$1 | 7.62 |
| JP12.3 | 2_6_N$2 | — | R4 10K to 2_6_N$1 | 7.62 |
| JP12.4 | 2_6_N$3 | S2.P$2 (2) | — | 9.94 |
| JP13.2 | 2_7_N$2 | U1.3 (GND) | — | 11.21 |
| JP13.3 | 2_7_N$2 | U1.3 (GND) | — | 11.21 |
| JP13.4 | 2_7_N$3 | U1.1 (VCC) | — | 9.72 |
| JP14.2 | 2_5_N$2 | — | R5 10K to 2_5_N$1 | 7.68 |
| JP14.3 | 2_5_N$2 | — | R5 10K to 2_5_N$1 | 7.68 |
| JP14.4 | 2_5_N$3 | — | R7 PHOTOCELLPTH to 2_5_N$1 | 10.79 |
| JP15.2 | 2_4_N$2 | JP19.1 | R6 1M to 2_4_N$1 | 12.48 |
| JP15.3 | 2_4_N$2 | JP19.1 | R6 1M to 2_4_N$1 | 12.48 |
| JP16.4 | 1_N$2 | U2.B1, U2.B2, U2.HB | — | 19.32 |
| JP16.2 | 1_N$3 | U2.HA, UNK1_R1.P$2 (2) | — | 31.73 |
| JP16.3 | 1_N$3 | U2.HA, UNK1_R1.P$2 (2) | — | 31.73 |
| JP9.2 | 2_1_N$2 | — | R1 10k to 2_1_N$1 | 8.67 |
| JP9.3 | 2_1_N$2 | — | R1 10k to 2_1_N$1 | 8.67 |
| JP9.4 | 2_1_N$3 | S1.3 (2) | — | 17.71 |
<!-- catalogue-blocks:end -->
