<!-- oomp:reference:start -->
# Spark Fun Blackberry Trackballer Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_blackberry_trackballer_breakout_spark_fun_blackberry_trackballer_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_blackberry_trackballer_breakout_spark_fun_blackberry_trackballer_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f2ec225536c7f22264112db669f1b2bc930551494337c07bbba885ae6b91a3db`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_trackball_sparkfun` · proposed · machine · 59 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_blackberry_trackballer_breakout_spark_fun_blackberry_trackballer_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Trackball switch | BTN reaches the button and R5 to VCC. The other contacts supply VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Lighting control | BLU, RED, GRN and WHT each feed one LED through 180 ohms. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Direction outputs | UP, DWN, LFT and RHT come from U1 through U4 respectively. |
<!-- catalogue-blocks:end -->
