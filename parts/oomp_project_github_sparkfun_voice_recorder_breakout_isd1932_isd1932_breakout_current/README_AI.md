<!-- oomp:reference:start -->
# ISD1932 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_voice_recorder_breakout_isd1932_isd1932_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_voice_recorder_breakout_isd1932_isd1932_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `256949d13da2c51a90c73738a88890f4865716a8165397745ab29fb7168004e0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_recorder_sparkfun` · proposed · machine · 88 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_voice_recorder_breakout_isd1932_isd1932_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B5) | Supply | 5V and ground feed U1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B6) | Speaker output | SP+ and SP- share U1 and U3. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B7) | Clock and LED | XCLK and LED go to U1. LED also reaches R4. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B8) | Record control | REC, FT, FMC1, FMC2, AGC and ROSC reach U1. C7 shunts AGC. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | Address inputs | S0 to S3 and E0 to E3 connect directly to U1. |
<!-- catalogue-blocks:end -->
