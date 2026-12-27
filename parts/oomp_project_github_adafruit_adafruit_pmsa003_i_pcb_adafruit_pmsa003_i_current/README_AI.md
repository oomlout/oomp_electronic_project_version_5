<!-- oomp:reference:start -->
# Adafruit PMSA003 I

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_pmsa003_i_pcb_adafruit_pmsa003_i_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_pmsa003_i_pcb_adafruit_pmsa003_i_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ff4e9fb6615f02510e99326a88b53effa681c9254d48b918333ddfac2129881e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mixed_i2c_adafruit` · partial · machine · 78 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

JP2 exposes the translated bus on pins 8 and 10. Sensor absent from schematic as standalone IC. IC1 5.0V and flying capacitor.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pmsa003_i_pcb_adafruit_pmsa003_i_current/functional_blocks.html
<!-- catalogue-blocks:end -->
