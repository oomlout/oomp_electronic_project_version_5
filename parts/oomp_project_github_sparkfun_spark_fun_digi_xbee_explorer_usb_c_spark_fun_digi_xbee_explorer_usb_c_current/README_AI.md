<!-- oomp:reference:start -->
# Spark Fun Digi XBee Explorer USB C

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3f1c61f5fa30d115592f3e7d989338f9bdb357bcd7b1025e33733af79be3be6b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_xbee_sparkfun` · proposed · machine · 164 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B12) | VIN contact | VIN to U2. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B13) | Enable contact | EN to U2. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B14) | Radio control | SCL without SDA. SPI clock, select and PICO are here. POCI is on J6. Check RTS, CTS and sleep. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B15) | Radio serial | D13/TXO and D14/RXI reach J2. POCI alone is not SPI. D11/SDA pairs with SCL on J5. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B16) | XBee socket | D1 supplies SCL. D2 to D4 and D12 carry SPI. D13 and D14 carry UART. D11 supplies SDA. |
<!-- catalogue-blocks:end -->
