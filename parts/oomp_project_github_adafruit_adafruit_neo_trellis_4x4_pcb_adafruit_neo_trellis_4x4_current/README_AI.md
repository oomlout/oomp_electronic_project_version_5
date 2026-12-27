<!-- oomp:reference:start -->
# Adafruit Neo Trellis 4x4

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c5aed838188a5a9e207e0b8c1540ba438cc22ae07229671e9b2e1ad806f68ee4`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_keypad_adafruit` · proposed · machine · 247 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B31) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B32) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B33) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B34) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B36) → [LED2](oomp_normalized/presentation/functional_blocks.html#B44) → [LED3](oomp_normalized/presentation/functional_blocks.html#B45) → [LED4](oomp_normalized/presentation/functional_blocks.html#B46) → [LED5](oomp_normalized/presentation/functional_blocks.html#B47) → [LED6](oomp_normalized/presentation/functional_blocks.html#B48) → [LED7](oomp_normalized/presentation/functional_blocks.html#B49) → [LED8](oomp_normalized/presentation/functional_blocks.html#B50) → [LED9](oomp_normalized/presentation/functional_blocks.html#B51) → [LED10](oomp_normalized/presentation/functional_blocks.html#B37) → [LED12](oomp_normalized/presentation/functional_blocks.html#B39) → [LED11](oomp_normalized/presentation/functional_blocks.html#B38) → [LED13](oomp_normalized/presentation/functional_blocks.html#B40) → [LED14](oomp_normalized/presentation/functional_blocks.html#B41) → [LED15](oomp_normalized/presentation/functional_blocks.html#B42) → [LED16](oomp_normalized/presentation/functional_blocks.html#B43)

Input side · IC3.4

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
