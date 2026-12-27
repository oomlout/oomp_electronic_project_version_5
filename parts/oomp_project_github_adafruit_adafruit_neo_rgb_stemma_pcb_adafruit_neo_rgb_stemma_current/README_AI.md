<!-- oomp:reference:start -->
# Adafruit Neo RGB Stemma

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_rgb_stemma_pcb_adafruit_neo_rgb_stemma_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_rgb_stemma_pcb_adafruit_neo_rgb_stemma_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `de90d6d3f1e7fa33cba954fc0e44e108c5b44867ec175f2a5c6aed9c3f1e1ff5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_rgb_adafruit` · proposed · machine · 75 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_rgb_stemma_pcb_adafruit_neo_rgb_stemma_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Pixel control | SIGNAL goes to IC3. VIN and GND are shared with X4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Input tap | SIGNAL reaches IC3 before the buffer. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Data output | DOUT comes directly from IC1 DO. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[IC1](oomp_normalized/presentation/functional_blocks.html#B12)

Input side · IC3.6

Output side · JP3.1
<!-- catalogue-blocks:end -->
