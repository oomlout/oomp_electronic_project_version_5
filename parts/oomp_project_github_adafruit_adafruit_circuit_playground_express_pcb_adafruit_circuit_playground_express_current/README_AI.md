<!-- oomp:reference:start -->
# Adafruit Circuit Playground Express

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `205b1f79969c0a423794de529b17aa1581dac1438070064f0e67caf4d3e45283`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wearable_adafruit` · proposed · machine · 249 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/functional_blocks.html

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED6](oomp_normalized/presentation/functional_blocks.html#B32) → [LED7](oomp_normalized/presentation/functional_blocks.html#B33) → [LED8](oomp_normalized/presentation/functional_blocks.html#B34) → [LED9](oomp_normalized/presentation/functional_blocks.html#B35) → [LED10](oomp_normalized/presentation/functional_blocks.html#B27) → [LED2](oomp_normalized/presentation/functional_blocks.html#B28) → [LED1](oomp_normalized/presentation/functional_blocks.html#B26) → [LED3](oomp_normalized/presentation/functional_blocks.html#B29) → [LED4](oomp_normalized/presentation/functional_blocks.html#B30) → [LED5](oomp_normalized/presentation/functional_blocks.html#B31)

Input side · U$5.38

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
