<!-- oomp:reference:start -->
# Adafruit Macro Pad 2040

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6474105215ad06545725f50597776197745364278e7cbae36b27c8840b97573b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_keypad_adafruit` · partial · machine · 315 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

IC1 selects AHC technology but both CAD values say 74HCT1G125DBV. Verify fitted logic family before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/functional_blocks.html

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B3) → [LED2](oomp_normalized/presentation/functional_blocks.html#B3) → [LED3](oomp_normalized/presentation/functional_blocks.html#B3) → [LED4](oomp_normalized/presentation/functional_blocks.html#B3) → [LED5](oomp_normalized/presentation/functional_blocks.html#B3) → [LED6](oomp_normalized/presentation/functional_blocks.html#B3) → [LED7](oomp_normalized/presentation/functional_blocks.html#B3) → [LED8](oomp_normalized/presentation/functional_blocks.html#B3) → [LED9](oomp_normalized/presentation/functional_blocks.html#B3) → [LED10](oomp_normalized/presentation/functional_blocks.html#B3) → [LED11](oomp_normalized/presentation/functional_blocks.html#B3) → [LED12](oomp_normalized/presentation/functional_blocks.html#B3)

Input side · IC1.4

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
