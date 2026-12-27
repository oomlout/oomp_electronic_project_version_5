<!-- oomp:reference:start -->
# Adafruit QT Py ESP32 S2 u FL

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_qt_py_esp32_s2_pcb_adafruit_qt_py_esp32_s2_u_fl_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_qt_py_esp32_s2_pcb_adafruit_qt_py_esp32_s2_u_fl_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fcc25a193fda4a68229e74c6698f75f1bb39cf7aece98a4e8ba995060af3f49f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_usb_adafruit` · proposed · machine · 189 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_s2_pcb_adafruit_qt_py_esp32_s2_u_fl_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | QT Py input row | Seven pairs of lands carry A0 to A3, SCL, SDA and TX. RX is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | QT Py SPI row | Seven pairs of lands carry MISO, MOSI, SCK, RX, +5V, 3.3V and ground. TX is on JP1. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B21)

Input side · U$15.43

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
