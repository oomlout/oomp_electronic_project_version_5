<!-- oomp:reference:start -->
# RP2040 Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f06eda39fe3a9f93d7802a5bfa5244b9899c4bad95acb1daa599406952640dba`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_rp2040_sparkfun` · proposed · machine · 260 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B29) | Thing Plus SPI | SPI0 clock and data, UART0, ADC0 to ADC3, AVDD, reset and WS2812_DO from U6. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B30) | SWD debug | SWDCK, SWDIO and reset reach U5 alongside 3.3V and ground. SWO is open. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B31) | Thing Plus I/O | I2C1_SCL/GPIO23 and I2C1_SDA with GPIO16 to GPIO22, EN, V_BATT and V_USB. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[U6](oomp_normalized/presentation/functional_blocks.html#B36)

Input side · U5.11

Output side · J7.16
<!-- catalogue-blocks:end -->
