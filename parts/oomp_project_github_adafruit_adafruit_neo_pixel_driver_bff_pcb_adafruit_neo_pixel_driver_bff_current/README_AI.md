<!-- oomp:reference:start -->
# Adafruit Neo Pixel Driver BFF

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pixel_driver_bff_pcb_adafruit_neo_pixel_driver_bff_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_pixel_driver_bff_pcb_adafruit_neo_pixel_driver_bff_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `92a0669b39f39c2205c453b9ce7712187e8b58f98a18dacef17e39476b539cbf`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_adafruit` · proposed · machine · 57 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_driver_bff_pcb_adafruit_neo_pixel_driver_bff_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Pixel buffer input | NEOPIXEL reaches IC2 input and all six jumper options. NEO0 carries the buffered output via R1. |
<!-- catalogue-blocks:end -->
