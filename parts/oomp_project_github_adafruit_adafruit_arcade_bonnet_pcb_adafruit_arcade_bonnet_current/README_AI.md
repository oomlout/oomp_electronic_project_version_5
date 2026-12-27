<!-- oomp:reference:start -->
# Adafruit Arcade Bonnet

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `71f5488cee0baca8a16824b28f7e31527e9d0a6b259709d6ee5bacd320cf4b7d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_shield_arcade_adafruit` · proposed · machine · 180 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B8) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B11) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B13) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B14) | Pi signal row | BCLK, LRCLK and DIN serve U1. SCL/SDA, SPI, serial and GPIO share the row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Ground access | Shared contacts on GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Ground access | Shared contacts on GND. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Joystick axes | XOUT and YOUT reach IC2. |
| [JOY1](oomp_normalized/presentation/functional_blocks.html#B18) | Joystick contacts | J1_0–3 and ground reach the direction inputs. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi arcade inputs and audio | GPIO lines share the Pi rows with the BCLK, LRCLK and DIN digital audio path. |
<!-- catalogue-blocks:end -->
