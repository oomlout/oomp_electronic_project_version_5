<!-- oomp:reference:start -->
# Adafruit Neo Trellis M4

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7e1f8e08519355c4f8a29b1b776f96bbdd2ce39ebb9df68699644ffe1cbb2d77`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_keypad_adafruit` · partial · machine · 552 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm IC1 drive family. The 74HCT1G125DBV value conflicts with the AHC device.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B59) | Edge expansion | The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B60) | Edge expansion | The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B61) | Edge expansion | The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B62) | Edge expansion | The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B63) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B68) → [LED2](oomp_normalized/presentation/functional_blocks.html#B79) → [LED3](oomp_normalized/presentation/functional_blocks.html#B90) → [LED4](oomp_normalized/presentation/functional_blocks.html#B94) → [LED5](oomp_normalized/presentation/functional_blocks.html#B95) → [LED6](oomp_normalized/presentation/functional_blocks.html#B96) → [LED7](oomp_normalized/presentation/functional_blocks.html#B97) → [LED8](oomp_normalized/presentation/functional_blocks.html#B98) → [LED9](oomp_normalized/presentation/functional_blocks.html#B99) → [LED10](oomp_normalized/presentation/functional_blocks.html#B69) → [LED12](oomp_normalized/presentation/functional_blocks.html#B71) → [LED11](oomp_normalized/presentation/functional_blocks.html#B70) → [LED13](oomp_normalized/presentation/functional_blocks.html#B72) → [LED14](oomp_normalized/presentation/functional_blocks.html#B73) → [LED15](oomp_normalized/presentation/functional_blocks.html#B74) → [LED16](oomp_normalized/presentation/functional_blocks.html#B75) → [LED17](oomp_normalized/presentation/functional_blocks.html#B76) → [LED18](oomp_normalized/presentation/functional_blocks.html#B77) → [LED19](oomp_normalized/presentation/functional_blocks.html#B78) → [LED20](oomp_normalized/presentation/functional_blocks.html#B80) → [LED21](oomp_normalized/presentation/functional_blocks.html#B81) → [LED22](oomp_normalized/presentation/functional_blocks.html#B82) → [LED23](oomp_normalized/presentation/functional_blocks.html#B83) → [LED24](oomp_normalized/presentation/functional_blocks.html#B84) → [LED25](oomp_normalized/presentation/functional_blocks.html#B85) → [LED26](oomp_normalized/presentation/functional_blocks.html#B86) → [LED28](oomp_normalized/presentation/functional_blocks.html#B88) → [LED27](oomp_normalized/presentation/functional_blocks.html#B87) → [LED29](oomp_normalized/presentation/functional_blocks.html#B89) → [LED30](oomp_normalized/presentation/functional_blocks.html#B91) → [LED31](oomp_normalized/presentation/functional_blocks.html#B92) → [LED32](oomp_normalized/presentation/functional_blocks.html#B93)

Input side · IC1.4

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
