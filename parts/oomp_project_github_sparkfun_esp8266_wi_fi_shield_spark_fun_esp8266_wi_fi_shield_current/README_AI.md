<!-- oomp:reference:start -->
# Spark Fun ESP8266 Wi Fi Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e81a719d1404b0590a5a75132f2c7daca275b8acfb44084ba45fdf0bbeb90123`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_uart_sparkfun` · proposed · machine · 189 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B23) | Arduino radio serial | Hardware and software serial pairs share the rows with ARD_RST, 5 V and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B24) | ESP8266 contacts | GPIO, ADC, XPD and reset reach U2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | FTDI serial access | RX_HIGH, TX_HIGH, DTR and ground reach this serial row. |
<!-- catalogue-blocks:end -->
