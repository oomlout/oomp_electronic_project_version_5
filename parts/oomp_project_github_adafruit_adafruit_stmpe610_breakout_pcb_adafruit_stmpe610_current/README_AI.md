<!-- oomp:reference:start -->
# Adafruit STMPE610

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `655d90b019c1c096fe4b7eddef01184c0ed532c7ecf181b87d2fd7eb9288b2e8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_touch_adafruit` · proposed · machine · 64 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch controller | MODE selects SCL/SDA or SCLK and CS with A0/MISO and MOSI. GPIO2, GPIO3 and INT reach U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Panel + | X+ and Y+ share U1 and U$7. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Panel - | X- and Y- share U1 and U$7. |
<!-- catalogue-blocks:end -->
