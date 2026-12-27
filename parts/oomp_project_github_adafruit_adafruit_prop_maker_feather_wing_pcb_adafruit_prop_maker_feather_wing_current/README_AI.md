<!-- oomp:reference:start -->
# Adafruit Prop Maker Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_prop_maker_feather_wing_pcb_adafruit_prop_maker_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_prop_maker_feather_wing_pcb_adafruit_prop_maker_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `259dc11b8b6beb0bf5a1b419bb162a137e43b1fe96115ff374e1618a1bc97c90`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mixed_shield_adafruit` · proposed · machine · 168 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_prop_maker_feather_wing_pcb_adafruit_prop_maker_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B19) | Feather sensor and lighting I/O | SCL and SDA accompany IRQ, SWITCH, NEOPIXEL and separate red, green and blue signals. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Prop controls | SCL/SDA and IRQ serve the accelerometer. RGB, NEOPIXEL and POWER reach switched branches. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B21) | Audio and host I/O | A0 feeds VR2. SPI and RX/TX contacts pass through from MS1. |
| [EN_PINS0](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | ENABLE and ground reach the power switch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Switch contact | SWITCH and ground reach the host input. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B24) | RGB output | V+ and three switched resistor branches reach the four contacts. |
<!-- catalogue-blocks:end -->
