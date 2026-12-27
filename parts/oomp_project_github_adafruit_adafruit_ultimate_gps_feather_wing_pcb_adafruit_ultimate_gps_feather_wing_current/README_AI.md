<!-- oomp:reference:start -->
# Adafruit Ultimate GPS Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ultimate_gps_feather_wing_pcb_adafruit_ultimate_gps_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ultimate_gps_feather_wing_pcb_adafruit_ultimate_gps_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5c919f279d6c397f7244bfdc358951e413d4ebe16d9d3174ab7f4a1852adc60b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gps_shield_uart_adafruit` · proposed · machine · 100 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_feather_wing_pcb_adafruit_ultimate_gps_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B11) | Feather GPS serial | SJ2 and SJ3 cross the receiver and Feather serial lines. SJ1 links reset. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Serial access | Receiver TX and RX reach SJ2 and SJ3. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | GPS status | 1PPS, FIX, ENABLE and receiver reset reach the control branches. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Host breakout | MS1 GPIO11–13 share the row with USB and enable. |
<!-- catalogue-blocks:end -->
