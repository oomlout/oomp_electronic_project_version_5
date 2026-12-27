<!-- oomp:reference:start -->
# ESP32 S2 Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0e0ace40505e3f414303d454dd3a90515de13cc8da6071ee84e0c56f8bc3108f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wireless_sparkfun` · proposed · machine · 254 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | Thing Plus I/O | SCL and SDA also reach J3. Numbered I/O, EN, V_BATT and V_USB share this row. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B33) | Serial 0 | RX0 and TX0 with 21, 26, 38, 41/MTDI, 45 and 46. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B34) | Thing Plus SPI | A0 to A5, CHIP_PU, CIPO, COPI and SCK with 33/RX1, 34/TX1 and GPIO3. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B35) | JTAG debug | MTCK, MTDO, MTMS, 41/MTDI and CHIP_PU reach U1 with 3.3V and ground. |
<!-- catalogue-blocks:end -->
