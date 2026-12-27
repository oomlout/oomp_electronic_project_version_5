<!-- oomp:reference:start -->
# Adafruit Neo Pixel Ring 16 B

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_b_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_b_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a4d7b29d7e24dfa4c9344ed1b579ccfefc0403a86f231165cf1a4a8de8868e0e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_adafruit` · proposed · machine · 82 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_b_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B2) | Ring ground | Both contacts share the ring GND and bypass returns. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B3) | Ring ground | Both contacts share the ring GND and bypass returns. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Ring input | IN feeds LED1 DI through R1, value unspecified. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Ring output | OUT comes directly from LED16 DO. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Ring supply | Both contacts share +5V with all 16 pixel VDD pins. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | Ring supply | Both contacts share +5V with all 16 pixel VDD pins. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B1) → [LED10](oomp_normalized/presentation/functional_blocks.html#B1) → [LED11](oomp_normalized/presentation/functional_blocks.html#B1) → [LED12](oomp_normalized/presentation/functional_blocks.html#B1) → [LED13](oomp_normalized/presentation/functional_blocks.html#B1) → [LED14](oomp_normalized/presentation/functional_blocks.html#B1) → [LED15](oomp_normalized/presentation/functional_blocks.html#B1) → [LED16](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R1.2 (RESISTOR_0603_NOOUT, other side JP1.1)

Output side · JP2.1
<!-- catalogue-blocks:end -->
