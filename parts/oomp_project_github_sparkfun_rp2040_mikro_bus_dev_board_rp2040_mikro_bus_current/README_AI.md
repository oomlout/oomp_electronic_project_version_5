<!-- oomp:reference:start -->
# RP2040 Mikro BUS

[Definition](../../config/part_details/oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4cb92b7c878d9702af32fb8e12459e717f5665b85de9035eb6abda22e0c633b7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_rp2040_sparkfun` · proposed · machine · 280 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B29) | Thing Plus SPI | SPI0 clock and data, UART0, ADC0 to ADC3, AVDD, reset and WS2812_DO from D5. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B30) | SWD debug | SWDCK, SWDIO and reset reach U5 alongside 3.3V and ground. SWO is open. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B31) | Thing Plus I/O | I2C1_SCL/GPIO23 and I2C1_SDA with GPIO16 to GPIO22, EN, V_BATT and V_USB. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B33) | mikroBUS socket | UART0, ADC0, SPI0 with chip select, I2C1, GPIO13, GPIO16 and GPIO17 share the socket with 3.3V, V_USB and ground. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D5](oomp_normalized/presentation/functional_blocks.html#B37)

Input side · U5.11

Output side · J7.16
<!-- catalogue-blocks:end -->
