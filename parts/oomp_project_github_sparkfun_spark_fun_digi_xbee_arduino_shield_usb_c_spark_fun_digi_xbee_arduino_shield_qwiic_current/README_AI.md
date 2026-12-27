<!-- oomp:reference:start -->
# Spark Fun Digi XBee Arduino Shield Qwiic

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4cea4c9b6cf8115b2c6abb28cf82aef59669931688c0e818ed28bda2dcb8a395`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_xbee_sparkfun` · proposed · machine · 222 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B30) | Radio control | SCL without SDA. SPI clock, select and PICO are here. POCI is on J6. Check RTS, CTS and sleep. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B31) | Radio serial | D13/TXO and D14/RXI reach J2. POCI alone is not SPI. D11/SDA pairs with SCL on J5. |
| [B1](oomp_normalized/presentation/functional_blocks.html#B32) | Arduino host | R3_D1/SCL and R3_D11/SDA use translation. Check serial selection between D_RX/D_TX and D13/D14. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B33) | XBee socket | D1 supplies SCL. D2 to D4 and D12 carry SPI. D13 and D14 carry UART. D11 supplies SDA. |
<!-- catalogue-blocks:end -->
