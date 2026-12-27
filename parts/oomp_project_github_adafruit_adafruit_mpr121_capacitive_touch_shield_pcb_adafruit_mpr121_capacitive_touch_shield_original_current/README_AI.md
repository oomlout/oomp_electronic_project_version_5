<!-- oomp:reference:start -->
# Adafruit MPR121 Capacitive Touch Shield Original

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `41f7fb8d8a6b1e3eac9197b0935205f6af8470ba28db79ac53350d93970df808`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_touch_shield_i2c_adafruit` · proposed · machine · 167 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$41](oomp_normalized/presentation/functional_blocks.html#B8) | Arduino touch interface | SCL and SDA serve the touch controller alongside A0 to A5, D0 to D13 and reset. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B21) | Touch bus | SCL and SDA reach the shifters alongside D8–13. |
| [ADDR0](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | ADDR reaches U2 and R6. |
| [IRQ0](oomp_normalized/presentation/functional_blocks.html#B23) | Control contacts | IRQ reaches U2 and the indicator branch. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B24) | Touch electrode | ELEC6 reaches U2 and the matching clip. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B25) | Touch electrode | ELEC5 reaches U2 and the matching clip. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B26) | Touch electrode | ELEC4 reaches U2 and the matching clip. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B27) | Touch electrode | ELEC3 reaches U2 and the matching clip. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Touch electrode | ELEC2 reaches U2 and the matching clip. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | Touch electrode | ELEC1 reaches U2 and the matching clip. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B30) | Touch electrode | ELEC0 reaches U2 and the matching clip. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Touch electrode | ELEC11 reaches U2 and the matching clip. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B32) | Touch electrode | ELEC10 reaches U2 and the matching clip. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B33) | Touch electrode | ELEC9 reaches U2 and the matching clip. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B34) | Touch electrode | ELEC8 reaches U2 and the matching clip. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B35) | Touch electrode | ELEC7 reaches U2 and the matching clip. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B36) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B37) | Digital I/O | D0–7 pass to the Arduino. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B38) | Power and control | VIN, +3V, +5V and RESET reach the host. |
<!-- catalogue-blocks:end -->
