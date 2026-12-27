<!-- oomp:reference:start -->
# Adafruit 5in HDMI Backpack

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `52247d618cbb83c399977a0c6b7c1a0b7a7852e68f5874aa7431d187437b1ff0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_hdmi_adafruit` · proposed · machine · 408 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [BACKLITEPWM0](oomp_normalized/presentation/functional_blocks.html#B37) | Backlight control | U4 SHDN contact. |
| [GND0](oomp_normalized/presentation/functional_blocks.html#B38) | Ground | Circuit ground shared with X2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B39) | DDC power | 5.0V shared with X1 and U2. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B40) | DDC clock | SCL alone reaches X1 and U2. SDA is on JP5. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B41) | DDC data | SDA alone reaches X1 and U2. SCL is on JP4. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B42) | Input rail | VIN at X2 feeds U3 and U4. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B43) | Regulated rail | VDD comes from U3. |
<!-- catalogue-blocks:end -->
