<!-- oomp:reference:start -->
# Adafruit Circuit Playground

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `52eedae39cb60f23cb3bb3b764ac7adaecb088187fdbb66a5c1b00a7c1a22c94`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wearable_adafruit` · partial · machine · 250 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check SP1 fit. Its 8MM value uses BUZZER_SMT_5MM lands.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current/functional_blocks.html

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED6](oomp_normalized/presentation/functional_blocks.html#B39) → [LED7](oomp_normalized/presentation/functional_blocks.html#B40) → [LED8](oomp_normalized/presentation/functional_blocks.html#B41) → [LED9](oomp_normalized/presentation/functional_blocks.html#B42) → [LED10](oomp_normalized/presentation/functional_blocks.html#B34) → [LED2](oomp_normalized/presentation/functional_blocks.html#B35) → [LED1](oomp_normalized/presentation/functional_blocks.html#B33) → [LED3](oomp_normalized/presentation/functional_blocks.html#B36) → [LED4](oomp_normalized/presentation/functional_blocks.html#B37) → [LED5](oomp_normalized/presentation/functional_blocks.html#B38)

Input side · IC1.8

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
