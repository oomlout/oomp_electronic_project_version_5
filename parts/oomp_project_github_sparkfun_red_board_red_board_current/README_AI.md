<!-- oomp:reference:start -->
# Red Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_board_red_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_board_red_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4a3f36c5fafbcfa3cf488c3589afad820c3b3567f915ae353bc27edae2f75dce`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_sparkfun` · proposed · machine · 230 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_red_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B28) | Analog inputs | Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B29) | AVR programming | MISO and MOSI reach U4 with SCK, reset, ground and 5V. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B30) | Lower digital | RX-I and TX-O with digital lines 2 to 7. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B31) | Shield rails | VIN, 5V, 3.3V, reset and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B32) | Upper digital | SCK, MISO and MOSI share the row with digital I/O and AD4/SDA and AD5/SCL. |
<!-- catalogue-blocks:end -->
