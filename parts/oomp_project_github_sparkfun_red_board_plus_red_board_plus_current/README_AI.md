<!-- oomp:reference:start -->
# Red Board Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_board_plus_red_board_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `533e4df5b1201917bc0671430bbb5f7031653ecc2a90c7884f754e9de45b538f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_sparkfun` · proposed · machine · 272 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B34) | AVR programming | CIPO and COPI reach U4 with SCK, reset, ground and VCC. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B35) | Analog inputs | Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B36) | Shield rails | VIN, 5V, 3.3V, reset and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B37) | Upper digital | SCK, CIPO and COPI share the row with digital I/O and A4/SDA and A5/SCL. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B38) | Extra analog | A6 and A7 reach U4. DNP. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B39) | Upper digital | SCK, CIPO and COPI share the row with digital I/O and A4/SDA and A5/SCL. DNP. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B40) | Shield rails | VIN, 5V, 3.3V, reset and ground. DNP. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B41) | Analog inputs | Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. DNP. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B42) | Lower digital | RX-I and TX-O with digital lines 2 to 7. DNP. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B43) | Lower digital | RX-I and TX-O with digital lines 2 to 7. |
<!-- catalogue-blocks:end -->
