<!-- oomp:reference:start -->
# Itsy Bitsy Keybow 04

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_learning_system_guides_itsy_bitsy_keybow_04_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_learning_system_guides_itsy_bitsy_keybow_04_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6e7375d8751c82fd56f468bb042e9358b1ad28602df59dcf5231e63ddf85e6fd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_host_adapter_raspberry_pi_adafruit` · proposed · machine · 68 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_itsy_bitsy_keybow_04_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access | Connect a controller to the clock and data pair · Exposes D0, D1, D5_5V, D7, D9, D10, D11 and more · connects to RPI1 RASPBERRYPI_BPLUS_BONNETNODIM |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B2) | SPI access | Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to RPI1 RASPBERRYPI_BPLUS_BONNETNODIM |
<!-- catalogue-blocks:end -->
