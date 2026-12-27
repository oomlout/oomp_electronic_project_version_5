<!-- oomp:reference:start -->
# Adafruit Radio Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_radio_feather_wing_pcb_adafruit_radio_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_radio_feather_wing_pcb_adafruit_radio_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `62d73ccf6e3d98ec8f89e50275f14f1d0deb7d1f75de1e53d547cb09a1b57b89`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_spi_adafruit` · proposed · machine · 91 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_radio_feather_wing_pcb_adafruit_radio_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B5) | Feather radio interface | MISO, MOSI and SCK serve the radio. Verify the fitted module and select links. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | I²C access | SCL and SDA pass through from MS1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Serial access | RX and TX share this row with F. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Control contacts | CS, IRQ and RST reach U4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Power and control | VBAT, USB, EN and GPIO reach MS1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Digital I/O | DIO1 through DIO5 reach U4. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B11) | Host breakout | Host contacts pass through from MS1. See each pin for its GPIO assignment. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | Host contacts pass through from MS1. See each pin for its GPIO assignment. |
<!-- catalogue-blocks:end -->
