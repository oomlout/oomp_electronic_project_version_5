<!-- oomp:reference:start -->
# sparkfun 9dof razor imu

[Definition](../../config/part_details/oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `78ec8507a39b62caf9133fb96378c28bf4acc8cfd6773d3f21b6828ae8d73de0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_inertial_sparkfun` · proposed · machine · 187 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B17) | VIN input | VIN to U1. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B18) | Battery leads | GND to U1. V_BATT to U2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B19) | Analog and I/O | A0 through A4 and D8/D9 reach U4. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B20) | Digital serial | D0/RXI and D1/TXO reach U4. D10 to D13 are not the SD_SCK and SD data nets. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B21) | I2C and power | 3.3V to U1. GND to U1. SCL to U3. SDA to U3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B22) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |
<!-- catalogue-blocks:end -->
