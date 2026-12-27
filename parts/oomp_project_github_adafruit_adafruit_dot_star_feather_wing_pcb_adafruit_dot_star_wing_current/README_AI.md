<!-- oomp:reference:start -->
# Adafruit Dot Star Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_dot_star_feather_wing_pcb_adafruit_dot_star_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_dot_star_feather_wing_pcb_adafruit_dot_star_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b2f3dfbd903a1ab5e0d9bbd0008dbf4a4aff066f4be0d164ce941e41ac4ecaac`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_addressable_adafruit` · proposed · machine · 509 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dot_star_feather_wing_pcb_adafruit_dot_star_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B17) | Feather pixels | GPIO13 and GPIO11 reach CIN and DIN via SJ1 and SJ2. Check links before driving JP3 and JP4. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Pixel input | DIN feeds LED1. SJ2 can connect MS1 GPIO11. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Pixel clock | CIN feeds LED1. SJ1 can connect MS1 GPIO13. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED49](oomp_normalized/presentation/functional_blocks.html#B2) → [LED50](oomp_normalized/presentation/functional_blocks.html#B2) → [LED51](oomp_normalized/presentation/functional_blocks.html#B2) → [LED52](oomp_normalized/presentation/functional_blocks.html#B2) → [LED9](oomp_normalized/presentation/functional_blocks.html#B2) → [LED10](oomp_normalized/presentation/functional_blocks.html#B2) → [LED11](oomp_normalized/presentation/functional_blocks.html#B2) → [LED12](oomp_normalized/presentation/functional_blocks.html#B2) → [LED13](oomp_normalized/presentation/functional_blocks.html#B3) → [LED14](oomp_normalized/presentation/functional_blocks.html#B3) → [LED15](oomp_normalized/presentation/functional_blocks.html#B3) → [LED16](oomp_normalized/presentation/functional_blocks.html#B3) → [LED53](oomp_normalized/presentation/functional_blocks.html#B3) → [LED54](oomp_normalized/presentation/functional_blocks.html#B3) → [LED55](oomp_normalized/presentation/functional_blocks.html#B3) → [LED56](oomp_normalized/presentation/functional_blocks.html#B3) → [LED17](oomp_normalized/presentation/functional_blocks.html#B4) → [LED18](oomp_normalized/presentation/functional_blocks.html#B4) → [LED19](oomp_normalized/presentation/functional_blocks.html#B4) → [LED20](oomp_normalized/presentation/functional_blocks.html#B4) → [LED21](oomp_normalized/presentation/functional_blocks.html#B4) → [LED22](oomp_normalized/presentation/functional_blocks.html#B4) → [LED23](oomp_normalized/presentation/functional_blocks.html#B4) → [LED24](oomp_normalized/presentation/functional_blocks.html#B4) → [LED57](oomp_normalized/presentation/functional_blocks.html#B5) → [LED58](oomp_normalized/presentation/functional_blocks.html#B5) → [LED59](oomp_normalized/presentation/functional_blocks.html#B5) → [LED60](oomp_normalized/presentation/functional_blocks.html#B5) → [LED25](oomp_normalized/presentation/functional_blocks.html#B5) → [LED26](oomp_normalized/presentation/functional_blocks.html#B5) → [LED27](oomp_normalized/presentation/functional_blocks.html#B5) → [LED28](oomp_normalized/presentation/functional_blocks.html#B5) → [LED29](oomp_normalized/presentation/functional_blocks.html#B6) → [LED30](oomp_normalized/presentation/functional_blocks.html#B6) → [LED31](oomp_normalized/presentation/functional_blocks.html#B6) → [LED32](oomp_normalized/presentation/functional_blocks.html#B6) → [LED61](oomp_normalized/presentation/functional_blocks.html#B6) → [LED62](oomp_normalized/presentation/functional_blocks.html#B6) → [LED63](oomp_normalized/presentation/functional_blocks.html#B6) → [LED64](oomp_normalized/presentation/functional_blocks.html#B6) → [LED33](oomp_normalized/presentation/functional_blocks.html#B7) → [LED34](oomp_normalized/presentation/functional_blocks.html#B7) → [LED35](oomp_normalized/presentation/functional_blocks.html#B7) → [LED36](oomp_normalized/presentation/functional_blocks.html#B7) → [LED37](oomp_normalized/presentation/functional_blocks.html#B7) → [LED38](oomp_normalized/presentation/functional_blocks.html#B7) → [LED39](oomp_normalized/presentation/functional_blocks.html#B7) → [LED40](oomp_normalized/presentation/functional_blocks.html#B7) → [LED65](oomp_normalized/presentation/functional_blocks.html#B8) → [LED66](oomp_normalized/presentation/functional_blocks.html#B8) → [LED67](oomp_normalized/presentation/functional_blocks.html#B8) → [LED68](oomp_normalized/presentation/functional_blocks.html#B8) → [LED41](oomp_normalized/presentation/functional_blocks.html#B8) → [LED42](oomp_normalized/presentation/functional_blocks.html#B8) → [LED43](oomp_normalized/presentation/functional_blocks.html#B8) → [LED44](oomp_normalized/presentation/functional_blocks.html#B8) → [LED45](oomp_normalized/presentation/functional_blocks.html#B9) → [LED46](oomp_normalized/presentation/functional_blocks.html#B9) → [LED47](oomp_normalized/presentation/functional_blocks.html#B9) → [LED48](oomp_normalized/presentation/functional_blocks.html#B9) → [LED69](oomp_normalized/presentation/functional_blocks.html#B9) → [LED70](oomp_normalized/presentation/functional_blocks.html#B9) → [LED71](oomp_normalized/presentation/functional_blocks.html#B9) → [LED72](oomp_normalized/presentation/functional_blocks.html#B9)

Input side · JP3.1, SJ2.2

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
