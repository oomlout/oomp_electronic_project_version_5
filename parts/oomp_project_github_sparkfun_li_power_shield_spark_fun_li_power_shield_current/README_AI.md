<!-- oomp:reference:start -->
# Spark Fun Li Power Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1a884eaec52feee1b421881a99e50e584f6e7e09babb940515be0255de21c6ad`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_battery_sparkfun` · proposed · machine · 168 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Battery leads | JP1 parallels the JP13 cell connector. Verify polarity. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B27) | VBUS access | GND to U1. VBUS to U3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B28) | Host supply | 3.3-ARDUINO to U4. 5V to U2. GND to U1. RST to U4. VIN to U4. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B29) | Analog and I2C | A0 through A3 plus SDA-A4 and SCL-A5 parallel U4. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B30) | Host extension | D8 through D13, AREF and GND parallel the host. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B31) | Arduino serial | RX and TX share the host row with D2 to D7. |
| [U4](oomp_normalized/presentation/functional_blocks.html#B32) | Arduino host | SDA-A4 and SCL-A5 share JP7. Check the distinct SDA-R3 and SCL-R3 nets. RX and TX parallel JP8. |
<!-- catalogue-blocks:end -->
