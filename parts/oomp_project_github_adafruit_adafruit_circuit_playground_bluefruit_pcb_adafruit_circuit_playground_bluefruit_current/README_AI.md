<!-- oomp:reference:start -->
# Adafruit Circuit Playground Bluefruit

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ccfe842474402147d9fadcd9b0aec2fa2cbca0019f73258766b7c38550cc66fb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_wearable_adafruit` · proposed · machine · 310 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/functional_blocks.html

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED6](oomp_normalized/presentation/functional_blocks.html#B51) → [LED7](oomp_normalized/presentation/functional_blocks.html#B52) → [LED8](oomp_normalized/presentation/functional_blocks.html#B53) → [LED9](oomp_normalized/presentation/functional_blocks.html#B54) → [LED10](oomp_normalized/presentation/functional_blocks.html#B46) → [LED2](oomp_normalized/presentation/functional_blocks.html#B47) → [LED1](oomp_normalized/presentation/functional_blocks.html#B45) → [LED3](oomp_normalized/presentation/functional_blocks.html#B48) → [LED4](oomp_normalized/presentation/functional_blocks.html#B49) → [LED5](oomp_normalized/presentation/functional_blocks.html#B50)

Input side · U4.P$AD8

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
