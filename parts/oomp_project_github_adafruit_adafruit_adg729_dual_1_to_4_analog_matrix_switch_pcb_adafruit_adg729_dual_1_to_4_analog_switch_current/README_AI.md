<!-- oomp:reference:start -->
# Adafruit ADG729 Dual 1 to 4 Analog Switch

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_adg729_dual_1_to_4_analog_matrix_switch_pcb_adafruit_adg729_dual_1_to_4_analog_switch_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_adg729_dual_1_to_4_analog_matrix_switch_pcb_adafruit_adg729_dual_1_to_4_analog_switch_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `42db400189a7211d3239d66f51ca078b51b2d47bd66a5a49967d552f9a79c3a7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_switch_adafruit` · proposed · machine · 66 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_adg729_dual_1_to_4_analog_matrix_switch_pcb_adafruit_adg729_dual_1_to_4_analog_switch_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | Matrix control | SCL and SDA reach X2. A0, A1, DA and DB are also exposed. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | ADG729 channels | S1A to S4A and S1B to S4B reach the switch directly. Routing depends on its programmed state. |
<!-- catalogue-blocks:end -->
