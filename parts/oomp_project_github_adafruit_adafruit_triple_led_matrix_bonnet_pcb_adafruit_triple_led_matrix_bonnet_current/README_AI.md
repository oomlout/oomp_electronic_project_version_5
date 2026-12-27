<!-- oomp:reference:start -->
# Adafruit Triple LED Matrix Bonnet

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6adad420188309fb7514af6bbea38d94e8014a65b9e39c1fb78f44be7de3657e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_shield_matrix_adafruit` · proposed · machine · 223 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [M1](oomp_normalized/presentation/functional_blocks.html#B2) | RGB matrix | Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E. |
| [M2](oomp_normalized/presentation/functional_blocks.html#B3) | RGB matrix | Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E. |
| [M3](oomp_normalized/presentation/functional_blocks.html#B4) | RGB matrix | Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Power rails | Shared contacts on +5V, 3.3V, GND. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B6) | Pi matrix display I/O | Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground. |
<!-- catalogue-blocks:end -->
