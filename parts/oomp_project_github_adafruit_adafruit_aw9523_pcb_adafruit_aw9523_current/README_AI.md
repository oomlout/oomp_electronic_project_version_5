<!-- oomp:reference:start -->
# Adafruit AW9523

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_aw9523_pcb_adafruit_aw9523_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_aw9523_pcb_adafruit_aw9523_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f366d40077f3306b7a3bb306507a3b21622a4ffa51dfaf88f6c5cef144836b75`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_i2c_adafruit` · proposed · machine · 97 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_aw9523_pcb_adafruit_aw9523_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B1) | I²C and GPIO | SCL/SDA reach IC1 alongside INT and P0/P1 contacts. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Power rails | Shared contacts on VCC. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | The P0 and P1 lines reach IC1. Check the per-pin mapping for omitted channels. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Power rails | Shared contacts on VCC. |
<!-- catalogue-blocks:end -->
