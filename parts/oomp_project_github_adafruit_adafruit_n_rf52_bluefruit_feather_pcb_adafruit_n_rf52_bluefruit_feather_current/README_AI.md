<!-- oomp:reference:start -->
# Adafruit n RF52 Bluefruit Feather

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `646ae483639d20f4e1febe419b544555965275d258246ab9a28bd1d75d9e969e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_feather_adafruit` · proposed · machine · 205 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B26) | Feather expansion | U1 exposes analog channels and digital I/O with SPI, I²C, serial, DFU and reset lines. |
| [X1](oomp_normalized/presentation/functional_blocks.html#B27) | SWD programming | SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B28) | NFC contact | P0.10/NFC2 goes to U1. Check the antenna configuration. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B29) | NFC contact | P0.09/NFC1 goes to U1. Check the antenna configuration. |
<!-- catalogue-blocks:end -->
