<!-- oomp:reference:start -->
# Adafruit EZ Link Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `39c470fbc53c3954e2113d37daa1490baf9d65457997dfd9152c992bd1920b03`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_bluetooth_adafruit` · proposed · machine · 92 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B10) | Module SPI | CLK, MISO, MOSI and CS reach U1 with VBAT and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | +3V3 taps | All assigned contacts share +3V3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | Status | STATE reaches the BlueFruit module directly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | UART and flow | RXD_5V and DSR_5V reach IC1. TXD reaches U1. Check SJ1 for RTS or DTR. |
<!-- catalogue-blocks:end -->
