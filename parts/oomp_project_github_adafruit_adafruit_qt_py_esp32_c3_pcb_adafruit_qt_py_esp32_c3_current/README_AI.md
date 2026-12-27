<!-- oomp:reference:start -->
# Adafruit QT Py ESP32 C3

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9ed9cd6e2201dd5f3cd2b6f781c97255da7828f5ee939c2c0cce8631f4e44f4f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_usb_adafruit` · proposed · machine · 155 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | QT Py input row | Seven pairs of lands carry A0 to A3, SCL, SDA and TX. RX is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | QT Py SPI row | Seven pairs of lands carry MISO, MOSI, SCK, RX, +5V, 3.3V and ground. TX is on JP1. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B20)

Input side · R2.2 (10K, other side C2.1, C4.1, C6.1, C8.1, C10.1, C14.1, C15.1, C16.1, CONN1.2, JP3.5, JP3.5C, L1.1, LED1.2, R1.1, R7.1, U1.5, U2.11, U2.17, U2.31, U2.32), U2.6

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
