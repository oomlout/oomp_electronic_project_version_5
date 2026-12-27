<!-- oomp:reference:start -->
# Spark Fun Tsunami Qwiic

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `18cba59d08cc117ce7818cb9b58b31018c09a66b763d78d3f29d525cd7af3898`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_player_sparkfun` · partial · machine · 620 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U3 population. The source lists ATSAMS70N19A-AN and ATSAMS70N20A-AN for different voice counts.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B130) | Digital supply | 3.3V reaches U3 and the card circuitry. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B131) | Analog supply | VCCA reaches the analog codec rail. Verify the regulator before attaching a load. |
| [J17](oomp_normalized/presentation/functional_blocks.html#B132) | Analog return | AGND joins J14 and the codec. FB4 separates DGND. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B133) | Codec expansion | U7 shares SPI0, APDN, TDMI, TDMO, BCLK and LRCK with U3 and this row. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B134) | Debug signal | DBUG reaches U3. This single contact omits the other debug lines. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B135) | Power return | Both contacts provide the input return for J1. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B136) | MIDI ports | Input pins 4 and 5 serve the U6 optocoupler circuit. The output pair uses the buffered MOUT path. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B137) | Playing status | The PLAYING contact reaches U3 PA16. Check firmware state. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B138) | Input power | Both VIN pins reach Q1 ahead of REGINPUTS. Confirm supply polarity at J2. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B139) | Analog audio | AIN1L and AIN1R accompany four stereo output pairs. Check C39 to C46 coupling and AGND. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B140) | Digital triggers | UID1 to UID8 join U3 with separate return contacts. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B141) | Mixed triggers | UIA1 to UIA4 and UID9 to UID12 join U3 beside the return contacts. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B142) | Controller debug | SWCLK/TCK, SWDIO/TMS, TDI, TDO and NRESET reach U3 with 3.3V and return. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B143) | Serial target | RXD and TXD reach U3 with the digital return. Check unassigned contacts. |
<!-- catalogue-blocks:end -->
