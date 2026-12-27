<!-- oomp:reference:start -->
# Spark Fun Io T Red Board ESP32

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b95c5e482c7b2cf274ff9b321e84189c919f366f9aff3c341d05b588cb034f23`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp32_sparkfun` · proposed · machine · 422 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J16](oomp_normalized/presentation/functional_blocks.html#B64) | Battery leads | GND to U1. V_BATT to U5. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B65) | ESP32 JTAG | GPIO12/TDI, GPIO13/TCK, GPIO14/TMS and GPIO15/TDO reach U1. Verify links to other headers. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B66) | ADC inputs | ADC0 and ADC3 through ADC7 are repeated on both rows. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B67) | ADC inputs | ADC0 and ADC3 through ADC7 are repeated on both rows. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B68) | Serial I/O | RXD0 and TXD0 parallel the bridge path. Check GPIO13_HDR and GPIO14_HDR links. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B69) | Supply and LED | VIN, 5V and 3.3V are distinct. ESP32_EN and LED_DO share the rows. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B70) | Supply and LED | VIN, 5V and 3.3V are distinct. ESP32_EN and LED_DO share the rows. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B71) | Serial I/O | RXD0 and TXD0 parallel the bridge path. Check GPIO13_HDR and GPIO14_HDR links. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B72) | Shared buses | GPIO5 selects SPI with GPIO18, GPIO19 and GPIO23. SCL and SDA share the paired rows. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B73) | Shared buses | GPIO5 selects SPI with GPIO18, GPIO19 and GPIO23. SCL and SDA share the paired rows. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D7](oomp_normalized/presentation/functional_blocks.html#B76)

Input side · U1.24

Output side · JP10.1
<!-- catalogue-blocks:end -->
