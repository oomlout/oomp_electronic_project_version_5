<!-- oomp:reference:start -->
# Adafruit QT 5 3 V Shifter

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3fcb87584c89f1859243309f4e475ed930e79cc055af44d72bab310c207246fd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_i2c_adafruit` · proposed · machine · 53 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | VCC side | SCL and SDA run on the VCC side of Q2. Pins 1 and 2 expose VCC and 3.3V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | 3.3V side | SCL and SDA run on the 3.3V side of Q2. Pins 1 and 2 expose VCC and 3.3V. |
<!-- catalogue-blocks:end -->
