<!-- oomp:reference:start -->
# Spark Fun MP3 Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8cb1f5e2fb54e673e67ab43d65c0b0716dbbe6a5d4ad68fa4d8411df2f895ddd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 220 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino SPI | U7 buffers SCK, MOSI, selects and MP3 reset. MISO and DREQ return directly. SJ1 and SJ2 gate auxiliary signals. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B21) | SPI row | MOSI and SCK feed U7. MISO returns from U3 and U6. The open reset pad prevents a complete ISP connection. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B22) | Audio extension | Jack contacts after SJ3 to SJ5. Check GBUF versus GND selection before using the sleeve. |
<!-- catalogue-blocks:end -->
