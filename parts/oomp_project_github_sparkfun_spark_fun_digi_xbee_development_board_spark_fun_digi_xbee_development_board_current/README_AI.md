<!-- oomp:reference:start -->
# Spark Fun Digi XBee Development Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c2b24eb916453fd8d54dc45bdd6604a08875156e4c42847871999d15ec7c263e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_xbee_sparkfun` · proposed · machine · 252 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B30) | Enable contact | EN to U2. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B31) | VIN contact | VIN to U4. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B32) | Battery leads | GND to ALED0. V_BATT to U4. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B33) | Radio control | SCL without SDA. SPI clock, select and PICO are here. POCI is on J6. Check RTS, CTS and sleep. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B34) | Radio serial | D13/TXO and D14/RXI reach J2. POCI alone is not SPI. SDA is absent. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B35) | XBee socket | D1 supplies SCL. D2 to D4 and D12 carry SPI. D13 and D14 carry UART. D+ shares SDA. |
<!-- catalogue-blocks:end -->
