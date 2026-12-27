<!-- oomp:reference:start -->
# Spark Fun Voice Box Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_voice_box_shield_spark_fun_voice_box_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_voice_box_shield_spark_fun_voice_box_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5b6d3429c0389c078a8d7c0f94168cdab3ad0ba1e560d7dddb9890c9325f8b23`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_shield_speech_sparkfun` · proposed · machine · 119 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_voice_box_shield_spark_fun_voice_box_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino speech interface | TX and D-TX accompany RDY and speech controls. The RX label has no peer. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Audio output | AUDIO reaches C9 alongside ground. |
<!-- catalogue-blocks:end -->
