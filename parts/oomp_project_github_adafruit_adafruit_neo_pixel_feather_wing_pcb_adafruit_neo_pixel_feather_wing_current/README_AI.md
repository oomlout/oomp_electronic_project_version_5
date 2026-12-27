<!-- oomp:reference:start -->
# Adafruit Neo Pixel Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pixel_feather_wing_pcb_adafruit_neo_pixel_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_pixel_feather_wing_pcb_adafruit_neo_pixel_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `aca96abfdca3beaa3020d0079ff2ec26c9441bacdf9dc31c2f10f93e324a8268`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_shield_addressable_adafruit` · proposed · machine · 221 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_feather_wing_pcb_adafruit_neo_pixel_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B22) | Feather pixel control | Check SJ1 to SJ20 for the selected input. IC2 buffers the first pixel. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Pixel data input | DIN reaches IC2 and the input selection links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B24) | Pixel data output | LED32 DO ends the chain. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B25) → [LED2](oomp_normalized/presentation/functional_blocks.html#B36) → [LED3](oomp_normalized/presentation/functional_blocks.html#B47) → [LED4](oomp_normalized/presentation/functional_blocks.html#B51) → [LED5](oomp_normalized/presentation/functional_blocks.html#B52) → [LED6](oomp_normalized/presentation/functional_blocks.html#B53) → [LED25](oomp_normalized/presentation/functional_blocks.html#B42) → [LED26](oomp_normalized/presentation/functional_blocks.html#B43) → [LED7](oomp_normalized/presentation/functional_blocks.html#B54) → [LED8](oomp_normalized/presentation/functional_blocks.html#B55) → [LED9](oomp_normalized/presentation/functional_blocks.html#B56) → [LED10](oomp_normalized/presentation/functional_blocks.html#B26) → [LED11](oomp_normalized/presentation/functional_blocks.html#B27) → [LED12](oomp_normalized/presentation/functional_blocks.html#B28) → [LED27](oomp_normalized/presentation/functional_blocks.html#B44) → [LED28](oomp_normalized/presentation/functional_blocks.html#B45) → [LED13](oomp_normalized/presentation/functional_blocks.html#B29) → [LED14](oomp_normalized/presentation/functional_blocks.html#B30) → [LED15](oomp_normalized/presentation/functional_blocks.html#B31) → [LED16](oomp_normalized/presentation/functional_blocks.html#B32) → [LED17](oomp_normalized/presentation/functional_blocks.html#B33) → [LED18](oomp_normalized/presentation/functional_blocks.html#B34) → [LED29](oomp_normalized/presentation/functional_blocks.html#B46) → [LED30](oomp_normalized/presentation/functional_blocks.html#B48) → [LED19](oomp_normalized/presentation/functional_blocks.html#B35) → [LED20](oomp_normalized/presentation/functional_blocks.html#B37) → [LED21](oomp_normalized/presentation/functional_blocks.html#B38) → [LED22](oomp_normalized/presentation/functional_blocks.html#B39) → [LED23](oomp_normalized/presentation/functional_blocks.html#B40) → [LED24](oomp_normalized/presentation/functional_blocks.html#B41) → [LED31](oomp_normalized/presentation/functional_blocks.html#B49) → [LED32](oomp_normalized/presentation/functional_blocks.html#B50)

Input side · IC2.4

Output side · JP3.1
<!-- catalogue-blocks:end -->
