<!-- oomp:reference:start -->
# Spark Fun MP3 Breakout VS1033 D

[Definition](../../config/part_details/oomp_project_github_sparkfun_mp3_breakout_vs1033_d_spark_fun_mp3_breakout_vs1033_d_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mp3_breakout_vs1033_d_spark_fun_mp3_breakout_vs1033_d_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `806cf3cf727bcc46f971330052db7a02567aef1188fbf44fd501b70a70f8e724`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · partial · machine · 178 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm the fitted codec and pinout. Project VS1033D, U2 value VS1053, symbol VS1033.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mp3_breakout_vs1033_d_spark_fun_mp3_breakout_vs1033_d_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B32) | Line input and I/O | LINEIN feeds R13. VCO and GPIO4 to GPIO7 reach U2. AGND can link to GND via JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B33) | Codec control | U2 RX, TX, DREQ, BSYNC, RESET and GPIO2/3. MICN is direct and MICP feeds R12. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B34) | SPI and outputs | CS, SCLK, SI and SO reach U2. LEFT, RIGHT and GBUF also feed RC branches. GPIO0 and GPIO1 have pulls to GND. |
<!-- catalogue-blocks:end -->
