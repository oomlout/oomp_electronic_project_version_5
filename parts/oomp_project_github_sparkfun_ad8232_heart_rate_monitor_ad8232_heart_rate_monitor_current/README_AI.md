<!-- oomp:reference:start -->
# AD8232 Heart Rate Monitor

[Definition](../../config/part_details/oomp_project_github_sparkfun_ad8232_heart_rate_monitor_ad8232_heart_rate_monitor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ad8232_heart_rate_monitor_ad8232_heart_rate_monitor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6bf7ac3b9042b4ddb9a2b22b0fdc932229769b868aa2b5f1f45f46d8d7b0f7e9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_analog_sparkfun` · proposed · machine · 91 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ad8232_heart_rate_monitor_ad8232_heart_rate_monitor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | AD8232 electrode contacts | LA and RA reach U1 +IN and -IN through R3 and R4. RL reaches RLD through R5. JP2 parallels all three contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | AD8232 output and lead status | SIGNAL_OUT taps U1 OUT and the optional LED branch. LO+, LO- and SDN connect to U1, with 3.3V and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.2 | LA | JP2.RING (RIGHT) | R1 10M to Net-(R1-Pad2), R3 180k to Net-(U1-+IN) | 21.38 |
| JP1.3 | RA | JP2.SLEEVE | R2 10M to Net-(R1-Pad2), R4 180k to Net-(U1--IN) | 23.91 |
| JP1.1 | RL | JP2.TIP (LEFT) | R5 360k to Net-(U1-RLD) | 16.72 |
| JP3.5 | LO+ | U1.12 (LO+) | — | 22.10 |
| JP3.4 | LO- | U1.11 (LO-) | — | 23.11 |
| JP3.6 | SDN | U1.13 (~{SDN}) | R15 10K to 3.3V | 23.87 |
| JP3.3 | SIGNAL_OUT | U1.10 (OUT) | C1 1.5nF to Net-(C1-Pad2), R9 1M to Net-(U1-OPAMP-), R16 1k to Net-(D1-PadA) | 32.63 |
<!-- catalogue-blocks:end -->
