<!-- oomp:reference:start -->
# SparkFun IoT RedBoard - ESP32-P4 & ESP32-C5 (WiFi/BLE)

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c96936d2e0ab0718f7b3c342ac4280261ed78dd2dd82f8aaf0c900fdeae578f9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp32_sparkfun` · proposed · machine · 617 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B7) | Shared buses | IO7 to IO10 carry SPI. IO26/27 share I2C with J1 and both flex connectors. Check 3.3V_P. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B67) | C5 programming | C5_RX and C5_TX reach U3. DTR and RTS drive Q2 and Q3 to control boot and reset. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B68) | Analog row | IOA49 to IOA54 join U1 and H1 in reverse numeric pin order. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B69) | Power and reset | VIN, 5V and 3.3V_P repeat at H1. Reset reaches U1. Check JP5 before using LED_DO from D5. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B70) | Digital row | UART0 TX and RX on IO37 and IO38 join U1 and H1 with IO0 through IO4 and IO11. |
| [H1](oomp_normalized/presentation/functional_blocks.html#B71) | RedBoard expansion | The 32 through-hole contacts repeat J7 to J10. IO37/38 carry UART0, IO7 to IO10 SPI and IO26/27 I2C. Check VIN and 3.3V_P. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D5](oomp_normalized/presentation/functional_blocks.html#B76)

Input side · U1.13

Output side · JP5.1
<!-- catalogue-blocks:end -->
