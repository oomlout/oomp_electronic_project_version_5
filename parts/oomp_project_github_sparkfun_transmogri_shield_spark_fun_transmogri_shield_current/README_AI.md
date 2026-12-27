<!-- oomp:reference:start -->
# Spark Fun Transmogri Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_transmogri_shield_spark_fun_transmogri_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_transmogri_shield_spark_fun_transmogri_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `dd0446daae8d897831c9f7b67ed54fd5df1545f39a83ef1b8837f9f09ad0d186`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_sparkfun` · proposed · machine · 94 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_transmogri_shield_spark_fun_transmogri_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | SPI adapter | Only MISO, MOSI and SCK are assigned on the six lands. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Digital and I2C row | Positions 8 to 10, AREF, ground, SCL and SDA have peers. Positions 11 to 13 end here. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Digital I/O | Contacts 0–7 map across the host rows. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | SPI and GPIO | MISO, MOSI and SCK share the row with pins 8–10. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B5) | Power and control | VIN, 5V, 3.3V and reset span the rows. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B6) | Host I²C | SCL/SDA and A0–3 reach the host rows. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Power and control | VIN, 5V, 3.3V and reset span the rows. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | Contacts 0–7 map across the host rows. |
<!-- catalogue-blocks:end -->
