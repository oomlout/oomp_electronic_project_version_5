<!-- oomp:reference:start -->
# Spark Fun Lil Soundie Audio Player

[Definition](../../config/part_details/oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a84d380482856dfebecb2e75d62188b982132a170f3780657060f5b6e546c01f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · partial · machine · 189 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm flash capacity and fitted device for U3. The 4MB value and AT25SF041 symbol are ambiguous.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B26) | Playback control | RX, TX and PWRBTN reach U2. L_AC and R_AC share the coupled jack signals. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B27) | Playback inputs | IO_00 through IO_05 reach U2 with R19 to R24 pulling down. VCC feeds D1. |
<!-- catalogue-blocks:end -->
