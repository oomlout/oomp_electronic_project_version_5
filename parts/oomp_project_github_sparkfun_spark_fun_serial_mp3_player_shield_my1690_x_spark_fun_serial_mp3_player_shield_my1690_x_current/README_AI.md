<!-- oomp:reference:start -->
# SparkFun Serial MP3 Player Shield - MY1690X-16S

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_serial_mp3_player_shield_my1690_x_spark_fun_serial_mp3_player_shield_my1690_x_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_serial_mp3_player_shield_my1690_x_spark_fun_serial_mp3_player_shield_my1690_x_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `eb4f0f9f971cdd8833a545fad3e94a2d13926404a70e362fb0a8f27f4291829b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_shield_serial_sparkfun` · proposed · machine · 156 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_serial_mp3_player_shield_my1690_x_spark_fun_serial_mp3_player_shield_my1690_x_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [B1](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino audio controls | SCL, SDA and reset share the rows with jumper options, 3.3 V, 5 V and ground. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B21) | Stereo line contacts | DAC_L and DAC_R reach pins 2 and 3 via C5 and C4 with VCC and return. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B22) | Open ISP footprint | The ISP label has no assigned electrical nets here. |
<!-- catalogue-blocks:end -->
