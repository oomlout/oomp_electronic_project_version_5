<!-- oomp:reference:start -->
# SparkFun Power Meter - ACS37800 (Qwiic)

[Definition](../../config/part_details/oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `45a11c23d00aedcaef52e54f1eb98955a202187f72757da7563768d16ec4e115`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_meter_i2c_sparkfun_x` · proposed · machine · 141 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B2) | Meter I²C | SDA and SCL share U1 and both Qwiic ports. Check I2C0 for pull-up bias. |
| [HI0](oomp_normalized/presentation/functional_blocks.html#B10) | High sense | HI feeds R6 and the optional IP+0 link. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B11) | Meter I/O | U1 DIO line with a 4.7k pull-down on IO0 or IO1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B12) | Meter I/O | U1 DIO line with a 4.7k pull-down on IO0 or IO1. |
| [LO0](oomp_normalized/presentation/functional_blocks.html#B13) | Low sense | R8 and R9 lead to VINN. Check VINN0 before assuming a return. |
<!-- catalogue-blocks:end -->
