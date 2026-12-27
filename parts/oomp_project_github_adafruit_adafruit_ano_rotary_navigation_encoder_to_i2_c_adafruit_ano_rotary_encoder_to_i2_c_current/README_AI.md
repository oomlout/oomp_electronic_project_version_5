<!-- oomp:reference:start -->
# Adafruit ANO Rotary Encoder to I2 C

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ano_rotary_navigation_encoder_to_i2_c_adafruit_ano_rotary_encoder_to_i2_c_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ano_rotary_navigation_encoder_to_i2_c_adafruit_ano_rotary_encoder_to_i2_c_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c0b9c2d777d52a311de62312965575b85c04c9ea3fabf18ec1200ff1baca50f0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_encoder_i2c_adafruit` · proposed · machine · 84 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ano_rotary_navigation_encoder_to_i2_c_adafruit_ano_rotary_encoder_to_i2_c_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | I²C access + UPDI programming | Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to X2 ATTINY8X6_QFN / CONN3 STEMMA_I2C_QT |
<!-- catalogue-blocks:end -->
