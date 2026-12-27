<!-- oomp:reference:start -->
# Adafruit Neo Jewel 7

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pixel_jewel_7_adafruit_neo_jewel_7_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_pixel_jewel_7_adafruit_neo_jewel_7_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1f2939cf90b5c189afe2cc562418b2967638120b68368b67704fdea85370563d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_adafruit` · proposed · machine · 43 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_jewel_7_adafruit_neo_jewel_7_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [DIN0](oomp_normalized/presentation/functional_blocks.html#B2) | Pixel data input | The single input pad feeds LED1 DI through 470 ohm R1. |
| [DOUT0](oomp_normalized/presentation/functional_blocks.html#B3) | Pixel data output | The single output pad connects directly to LED7 DO at the end of the chain. |
| [GND0](oomp_normalized/presentation/functional_blocks.html#B4) | Pixel return | Both ground pads share the seven LED returns and the capacitor returns. |
| [GND_2](oomp_normalized/presentation/functional_blocks.html#B5) | Pixel return | Both ground pads share the seven LED returns and the capacitor returns. |
| [VDD0](oomp_normalized/presentation/functional_blocks.html#B6) | Pixel supply | VDD supplies all seven LEDs and the four bypass capacitors. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R1.2 (470, other side DIN0.1)

Output side · DOUT0.1
<!-- catalogue-blocks:end -->
