<!-- oomp:reference:start -->
# Adafruit 5x5 Neo Pixel Grid BFF

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_5x5_neo_pixel_grid_bff_pcb_adafruit_5x5_neo_pixel_grid_bff_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_5x5_neo_pixel_grid_bff_pcb_adafruit_5x5_neo_pixel_grid_bff_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fc6238ba1f6989ead82f5a71bd0ccb06a9482aea53851341d1487ed378575c11`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_addressable_led_adafruit` · proposed · machine · 145 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_5x5_neo_pixel_grid_bff_pcb_adafruit_5x5_neo_pixel_grid_bff_current/functional_blocks.html

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B1) → [LED10](oomp_normalized/presentation/functional_blocks.html#B1) → [LED11](oomp_normalized/presentation/functional_blocks.html#B1) → [LED12](oomp_normalized/presentation/functional_blocks.html#B1) → [LED13](oomp_normalized/presentation/functional_blocks.html#B1) → [LED14](oomp_normalized/presentation/functional_blocks.html#B1) → [LED15](oomp_normalized/presentation/functional_blocks.html#B1) → [LED16](oomp_normalized/presentation/functional_blocks.html#B1) → [LED17](oomp_normalized/presentation/functional_blocks.html#B1) → [LED18](oomp_normalized/presentation/functional_blocks.html#B1) → [LED19](oomp_normalized/presentation/functional_blocks.html#B1) → [LED20](oomp_normalized/presentation/functional_blocks.html#B1) → [LED21](oomp_normalized/presentation/functional_blocks.html#B1) → [LED22](oomp_normalized/presentation/functional_blocks.html#B1) → [LED23](oomp_normalized/presentation/functional_blocks.html#B1) → [LED24](oomp_normalized/presentation/functional_blocks.html#B1) → [LED25](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · SJ2.2, SJ3.2, SJ4.2, TP1.P$1

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
