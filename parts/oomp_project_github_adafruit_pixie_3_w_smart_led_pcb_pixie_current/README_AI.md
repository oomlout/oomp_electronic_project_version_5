<!-- oomp:reference:start -->
# Pixie

[Definition](../../config/part_details/oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8123c3f05ebbbe0e156b6b1159949d7f59312e840e97ba8fd8f8bf7a66952eba`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_rgb_adafruit` · proposed · machine · 61 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [IN0](oomp_normalized/presentation/functional_blocks.html#B6) | Pixel in | DIN feeds IC1 RA5. Pins 1 and 3 carry 5V and GND. |
| [OUT0](oomp_normalized/presentation/functional_blocks.html#B7) | Pixel out | DOUT from RA4 reaches pin 2 via R8. Pins 1 and 3 carry 5V and GND. |
<!-- catalogue-blocks:end -->
