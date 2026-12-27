<!-- oomp:reference:start -->
# Spark Fun open Scale

[Definition](../../config/part_details/oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4d4c519ac63684e7d4ace36bc38dafd683d178ec882719664bd2c7acbd5ad35b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_load_cell_sparkfun` · proposed · machine · 219 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B32) | DVDD option | JP6 can select this 3.3V labelled contact or 5V for HX711 DVDD. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B33) | B channel | B+ and B- reach U1 directly. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B34) | Bridge corner | 2 to J5. A+ to JP11. Net-(J2-Pad1) to J2. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B35) | Bridge corner | 2 to J4. AVDD to C12. Net-(J3-Pad1) to J3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B36) | A channel | A+ and A- reach U1 through R4 and R3. AVDD and GND accompany the pair. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B37) | Temperature | TEMP_DAT reaches U4 and R14 pulls to 5V. Check the sensor protocol before connecting. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B38) | Bridge corner | GND to U1. Net-(J2-Pad1) to J4. Net-(J2-Pad2) to J3. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B39) | Bridge corner | A- to JP11. Net-(J2-Pad2) to J2. Net-(J3-Pad1) to J5. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B40) | FTDI serial | 5V to U1. DTR to C1. GND to U1. RXD to U4. TXD to U4. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B41) | AVR programming | D11 to D13 share the AVR programming row with RST, 5V and GND. |
<!-- catalogue-blocks:end -->
