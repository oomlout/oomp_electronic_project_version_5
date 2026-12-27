<!-- oomp:reference:start -->
# Spark Fun Analog MEMS Microphone Breakout ICS40180

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_analog_mems_microphone_breakout_ics_40180_spark_fun_analog_mems_microphone_breakout_ics40180_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_analog_mems_microphone_breakout_ics_40180_spark_fun_analog_mems_microphone_breakout_ics40180_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a71d36016b62fd40ef4fad12efc24d41eaed1b14a969d26a8b4274e383b372db`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 29 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_analog_mems_microphone_breakout_ics_40180_spark_fun_analog_mems_microphone_breakout_ics40180_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Amplified mic output | AUD on pin 3 comes from OPA344 OUT with R4 and C3 feedback. Pins 1 and 2 carry VCC and GND. |
<!-- catalogue-blocks:end -->
