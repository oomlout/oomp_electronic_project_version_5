<!-- oomp:reference:start -->
# Adafruit EYESPI Pi Beret

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_eyespi_pi_beret_pcb_adafruit_eyespi_pi_beret_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_eyespi_pi_beret_pcb_adafruit_eyespi_pi_beret_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `98798f411f1fae6a27a30d157d6a84031d0409596b12365f3163d4cb9dbf0d19`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_display_adafruit` · proposed · machine · 146 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_eyespi_pi_beret_pcb_adafruit_eyespi_pi_beret_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI2](oomp_normalized/presentation/functional_blocks.html#B7) | Pi display host | SPI and I²C reach X1. GPIO5, GPIO6 and GPIO13 take switches. GPIO18 drives BACKLITE. |
<!-- catalogue-blocks:end -->
