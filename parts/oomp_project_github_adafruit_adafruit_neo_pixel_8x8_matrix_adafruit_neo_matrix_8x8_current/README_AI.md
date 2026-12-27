<!-- oomp:reference:start -->
# Adafruit Neo Matrix 8x8

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pixel_8x8_matrix_adafruit_neo_matrix_8x8_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_pixel_8x8_matrix_adafruit_neo_matrix_8x8_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4f23a5c3330fe34154a6be5f12f79b9c18ea018297aa1871ff7add722f64b228`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_addressable_adafruit` · proposed · machine · 390 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_8x8_matrix_adafruit_neo_matrix_8x8_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Pixel input | Data feeds LED1 DI through R1. VDD and GND feed the matrix. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Pixel extension | LED64 DO passes out alongside VDD and GND. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B2) → [LED10](oomp_normalized/presentation/functional_blocks.html#B2) → [LED11](oomp_normalized/presentation/functional_blocks.html#B2) → [LED12](oomp_normalized/presentation/functional_blocks.html#B2) → [LED13](oomp_normalized/presentation/functional_blocks.html#B2) → [LED14](oomp_normalized/presentation/functional_blocks.html#B2) → [LED15](oomp_normalized/presentation/functional_blocks.html#B2) → [LED16](oomp_normalized/presentation/functional_blocks.html#B2) → [LED17](oomp_normalized/presentation/functional_blocks.html#B3) → [LED18](oomp_normalized/presentation/functional_blocks.html#B3) → [LED19](oomp_normalized/presentation/functional_blocks.html#B3) → [LED20](oomp_normalized/presentation/functional_blocks.html#B3) → [LED21](oomp_normalized/presentation/functional_blocks.html#B3) → [LED22](oomp_normalized/presentation/functional_blocks.html#B3) → [LED23](oomp_normalized/presentation/functional_blocks.html#B3) → [LED24](oomp_normalized/presentation/functional_blocks.html#B3) → [LED25](oomp_normalized/presentation/functional_blocks.html#B4) → [LED26](oomp_normalized/presentation/functional_blocks.html#B4) → [LED27](oomp_normalized/presentation/functional_blocks.html#B4) → [LED28](oomp_normalized/presentation/functional_blocks.html#B4) → [LED29](oomp_normalized/presentation/functional_blocks.html#B4) → [LED30](oomp_normalized/presentation/functional_blocks.html#B4) → [LED31](oomp_normalized/presentation/functional_blocks.html#B4) → [LED32](oomp_normalized/presentation/functional_blocks.html#B4) → [LED33](oomp_normalized/presentation/functional_blocks.html#B5) → [LED34](oomp_normalized/presentation/functional_blocks.html#B5) → [LED35](oomp_normalized/presentation/functional_blocks.html#B5) → [LED36](oomp_normalized/presentation/functional_blocks.html#B5) → [LED37](oomp_normalized/presentation/functional_blocks.html#B5) → [LED38](oomp_normalized/presentation/functional_blocks.html#B5) → [LED39](oomp_normalized/presentation/functional_blocks.html#B5) → [LED40](oomp_normalized/presentation/functional_blocks.html#B5) → [LED41](oomp_normalized/presentation/functional_blocks.html#B6) → [LED42](oomp_normalized/presentation/functional_blocks.html#B6) → [LED43](oomp_normalized/presentation/functional_blocks.html#B6) → [LED44](oomp_normalized/presentation/functional_blocks.html#B6) → [LED45](oomp_normalized/presentation/functional_blocks.html#B6) → [LED46](oomp_normalized/presentation/functional_blocks.html#B6) → [LED47](oomp_normalized/presentation/functional_blocks.html#B6) → [LED48](oomp_normalized/presentation/functional_blocks.html#B6) → [LED49](oomp_normalized/presentation/functional_blocks.html#B7) → [LED50](oomp_normalized/presentation/functional_blocks.html#B7) → [LED51](oomp_normalized/presentation/functional_blocks.html#B7) → [LED52](oomp_normalized/presentation/functional_blocks.html#B7) → [LED53](oomp_normalized/presentation/functional_blocks.html#B7) → [LED54](oomp_normalized/presentation/functional_blocks.html#B7) → [LED55](oomp_normalized/presentation/functional_blocks.html#B7) → [LED56](oomp_normalized/presentation/functional_blocks.html#B7) → [LED57](oomp_normalized/presentation/functional_blocks.html#B8) → [LED58](oomp_normalized/presentation/functional_blocks.html#B8) → [LED59](oomp_normalized/presentation/functional_blocks.html#B8) → [LED60](oomp_normalized/presentation/functional_blocks.html#B8) → [LED61](oomp_normalized/presentation/functional_blocks.html#B8) → [LED62](oomp_normalized/presentation/functional_blocks.html#B8) → [LED63](oomp_normalized/presentation/functional_blocks.html#B8) → [LED64](oomp_normalized/presentation/functional_blocks.html#B8)

Input side · R1.2 (RESISTOR0805_NOOUTLINE, other side JP1.1)

Output side · JP2.1
<!-- catalogue-blocks:end -->
