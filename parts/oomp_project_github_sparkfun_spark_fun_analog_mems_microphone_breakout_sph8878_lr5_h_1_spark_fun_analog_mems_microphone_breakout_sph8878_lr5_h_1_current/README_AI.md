<!-- oomp:reference:start -->
# Spark Fun Analog MEMS Microphone Breakout SPH8878 LR5 H 1

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_analog_mems_microphone_breakout_sph8878_lr5_h_1_spark_fun_analog_mems_microphone_breakout_sph8878_lr5_h_1_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_analog_mems_microphone_breakout_sph8878_lr5_h_1_spark_fun_analog_mems_microphone_breakout_sph8878_lr5_h_1_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c2c7eb7d556b794772da0133815c0d6ab1a2c579a2707e00debfa3c46ebe2fe2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 31 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_analog_mems_microphone_breakout_sph8878_lr5_h_1_spark_fun_analog_mems_microphone_breakout_sph8878_lr5_h_1_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Amplified mic output | AUD on pin 3 comes from OPA344 OUT with R4 and C3 feedback. Pins 1 and 2 carry VCC and GND. |
<!-- catalogue-blocks:end -->
