<!-- oomp:reference:start -->
# Adafruit I2 C to 8 Channel Solenoid Driver

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_i2_c_to_8_channel_solenoid_driver_pcb_adafruit_i2_c_to_8_channel_solenoid_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_i2_c_to_8_channel_solenoid_driver_pcb_adafruit_i2_c_to_8_channel_solenoid_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `70026beabee7d0238aa0c619770697ebabac4076bb070e7148b7ea4766b22415`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_solenoid_adafruit` · partial · machine · 203 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify D2 to D9 diode type and variant. The Schottky library device disagrees with 1N4148 values.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_to_8_channel_solenoid_driver_pcb_adafruit_i2_c_to_8_channel_solenoid_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | I2C and power | GND to IC1. SCL to IC1. SDA to IC1. VCC to ADDR0. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B33) | Address and IRQ | A0 to ADDR0. A1 to ADDR1. A2 to ADDR2. INTB to IC1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B34) | Port B | GPB0 to GPB7 reach IC1. JP7 gives the ground returns. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B35) | Port returns | All eight pins share GND beside JP6. |
<!-- catalogue-blocks:end -->
