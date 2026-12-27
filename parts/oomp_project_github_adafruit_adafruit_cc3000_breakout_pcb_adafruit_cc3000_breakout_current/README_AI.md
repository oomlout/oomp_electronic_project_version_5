<!-- oomp:reference:start -->
# Adafruit CC3000 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_cc3000_breakout_pcb_adafruit_cc3000_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_cc3000_breakout_pcb_adafruit_cc3000_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9ff85fc29e71bb165f555453d3b1b7bfe0ab514e9e5346815d705c4ca44ff878`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_wifi_adafruit` · proposed · machine · 114 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_cc3000_breakout_pcb_adafruit_cc3000_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Radio serial | TXD_3V and RXD_3V reach U1 directly with GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Wi-Fi control | MOSI, CLK, CS and VBAT_EN pass through U3. MISO and IRQ are direct 3V nets. |
<!-- catalogue-blocks:end -->
