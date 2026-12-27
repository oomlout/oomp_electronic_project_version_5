<!-- oomp:reference:start -->
# Adafruit DC+Stepper Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3baaea817749a5899e83f46af9096a5dc6d607286e2388fe1d74700650d9d4e9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_motor_shield_i2c_adafruit` · proposed · machine · 191 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B12) | Feather motor control | SCL and SDA address U2. VCC and ground accompany the control pair. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | I²C access | SCL and SDA reach U2 and R10. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Feather signal row | SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1. |
<!-- catalogue-blocks:end -->
