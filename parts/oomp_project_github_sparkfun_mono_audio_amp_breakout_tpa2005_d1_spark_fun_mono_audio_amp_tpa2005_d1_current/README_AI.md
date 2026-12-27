<!-- oomp:reference:start -->
# Spark Fun Mono Audio Amp TPA2005 D1

[Definition](../../config/part_details/oomp_project_github_sparkfun_mono_audio_amp_breakout_tpa2005_d1_spark_fun_mono_audio_amp_tpa2005_d1_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mono_audio_amp_breakout_tpa2005_d1_spark_fun_mono_audio_amp_tpa2005_d1_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `966a5807a54365a79de70c3b816b860b256d91115d80cba21f70f5a4de4c52e2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 50 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mono_audio_amp_breakout_tpa2005_d1_spark_fun_mono_audio_amp_tpa2005_d1_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Amplifier inputs | IN+ needs SJ1 or external volume wiring to reach C4. IN- feeds C3. R1A0 and R2A0 are DNP. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Speaker output | Pins 1 and 2 reach OUT+ and OUT- on U1 directly. Neither contact is ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Supply and shutdown | SDN* reaches U1 shutdown, R5 to VCC and R3 to Q1 base. VCC and GND supply U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B6) | Volume control contacts | IN+ and IN- flank pin 2 to C4. SJ1 may bypass the external control. Link state unknown. |
<!-- catalogue-blocks:end -->
